"""Keyboard listener for tracking Ctrl sequence and action keys."""

import time
from pynput import keyboard
from .config import CONFIG
from .actions import execute_action


class HotkeyListener:
    """Listens for keyboard events and manages state machine."""

    def __init__(self, tray_icon, overlay):
        self.tray_icon = tray_icon
        self.overlay = overlay

        self.key_sequence = []
        self.last_key_time = 0
        self.last_ctrl_press_time = 0  # Track last valid Ctrl press
        self.ctrl_press_start_time = 0  # Track when Ctrl was first pressed
        self.state = 'IDLE'  # IDLE or READY
        self.ctrl_is_pressed = False  # Track if Ctrl is currently held down

        self.trigger_count = CONFIG['trigger_count']
        self.sequence_timeout = CONFIG['sequence_timeout']
        self.min_press_interval = CONFIG['min_press_interval']
        self.max_hold_duration = CONFIG['max_hold_duration']
        self.action_timeout = CONFIG['action_timeout']
        self.action_map = CONFIG['actions']

    def reset_sequence(self):
        """Reset the key sequence and return to IDLE state."""
        self.key_sequence = []
        self.state = 'IDLE'
        self.ctrl_is_pressed = False
        self.tray_icon.set_state(0)
        self.overlay.hide()

    def _is_ctrl_left(self, key):
        """Check if the key is left Ctrl."""
        return key == keyboard.Key.ctrl_l

    def _is_escape(self, key):
        """Check if the key is Escape."""
        return key == keyboard.Key.esc

    def _get_letter(self, key):
        """Get letter from key if it's a letter key."""
        try:
            if hasattr(key, 'char') and key.char and key.char.isalpha():
                return key.char.lower()
        except AttributeError:
            pass
        return None

    def on_press(self, key):
        """Handle key press events."""
        current_time = time.time()

        # Check for total sequence timeout (entire sequence must complete within time limit)
        # This is checked in both on_press and check_timeout for immediate feedback
        if len(self.key_sequence) > 0 and self.state == 'IDLE':
            time_since_first_press = current_time - self.key_sequence[0]
            if time_since_first_press > self.sequence_timeout:
                self.reset_sequence()

        # Handle Escape key - always reset
        if self._is_escape(key):
            self.reset_sequence()
            return

        # Handle Ctrl left key
        if self._is_ctrl_left(key):
            # Ignore if Ctrl is already pressed (key repeat/long press)
            if self.ctrl_is_pressed:
                # Update last_key_time to prevent gap timeout while holding
                self.last_key_time = current_time
                return

            # Check if minimum time has passed since last valid Ctrl press
            # This prevents key repeat from being counted as separate presses
            time_since_last_ctrl = current_time - self.last_ctrl_press_time
            if time_since_last_ctrl < self.min_press_interval:
                # Update last_key_time to prevent gap timeout
                self.last_key_time = current_time
                return

            # Mark Ctrl as pressed and record start time
            self.ctrl_is_pressed = True
            self.ctrl_press_start_time = current_time
            self.last_ctrl_press_time = current_time

            # Only count Ctrl presses when not in READY state
            if self.state == 'IDLE':
                self.key_sequence.append(current_time)
                sequence_length = len(self.key_sequence)

                # Update tray icon
                self.tray_icon.set_state(min(sequence_length, 4))

                # Check if we've reached trigger count
                if sequence_length >= self.trigger_count:
                    self.state = 'READY'
                    self.overlay.show()

            self.last_key_time = current_time
            return

        # Handle letter keys when in READY state
        if self.state == 'READY':
            letter = self._get_letter(key)
            if letter and letter in self.action_map:
                action_name = self.action_map[letter]
                self.overlay.hide()
                execute_action(action_name)
                self.reset_sequence()
            # Any other key in READY state is ignored (only ESC cancels)
            return

        # If we're building a sequence (IDLE with some Ctrl presses) and a non-Ctrl key is pressed, reset
        if self.state == 'IDLE' and len(self.key_sequence) > 0:
            self.reset_sequence()

        self.last_key_time = current_time

    def on_release(self, key):
        """Handle key release events."""
        # Check Ctrl release and validate hold duration
        if self._is_ctrl_left(key):
            # Calculate how long the key was held
            hold_duration = time.time() - self.ctrl_press_start_time

            # If held too long, invalidate this press
            if hold_duration > self.max_hold_duration and self.state == 'IDLE':
                # Remove the last press from sequence if it exists
                if len(self.key_sequence) > 0:
                    self.key_sequence.pop()
                    # Update tray icon to reflect actual count
                    self.tray_icon.set_state(len(self.key_sequence))

            # Reset Ctrl pressed flag
            self.ctrl_is_pressed = False

    def check_timeout(self):
        """Check if sequence has timed out and reset if needed.

        Should be called periodically from main loop.
        """
        if len(self.key_sequence) > 0 and self.state == 'IDLE':
            current_time = time.time()
            time_since_first_press = current_time - self.key_sequence[0]
            if time_since_first_press > self.sequence_timeout:
                self.reset_sequence()

    def start(self):
        """Start the keyboard listener."""
        listener = keyboard.Listener(
            on_press=self.on_press,
            on_release=self.on_release
        )
        listener.start()
        return listener
