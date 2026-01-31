"""Overlay window for displaying available actions."""

import tkinter as tk
from tkinter import font as tkfont
from .config import CONFIG


class ActionOverlay:
    """Floating overlay window that displays available actions."""

    def __init__(self):
        self.root = None
        self.window = None
        self.visible = False
        self.action_timeout = CONFIG['action_timeout']
        self.actions = CONFIG['actions']

        # Thread-safe flags for show/hide requests
        self._show_requested = False
        self._hide_requested = False

        self._init_window()

    def _init_window(self):
        """Initialize the Tkinter window."""
        self.root = tk.Tk()
        self.root.withdraw()  # Hide main window

        self.window = tk.Toplevel(self.root)
        self.window.withdraw()  # Start hidden

        # Window properties
        self.window.overrideredirect(True)  # No window decorations
        self.window.attributes('-topmost', True)  # Always on top
        self.window.attributes('-alpha', 0.95)  # Slight transparency

        # Configure styling
        self.window.configure(bg='#2b2b2b')

        # Create content
        self._create_content()

        # Center on screen
        self._center_window()

    def _create_content(self):
        """Create the overlay content."""
        # Main frame with padding
        frame = tk.Frame(self.window, bg='#2b2b2b', padx=30, pady=20)
        frame.pack()

        # Title
        title_font = tkfont.Font(family='Segoe UI', size=14, weight='bold')
        title = tk.Label(
            frame,
            text='Quick Actions',
            font=title_font,
            bg='#2b2b2b',
            fg='#ffffff'
        )
        title.pack(pady=(0, 15))

        # Action items
        action_font = tkfont.Font(family='Segoe UI', size=11)
        for letter, action_name in sorted(self.actions.items()):
            action_text = f'[{letter.upper()}]  {self._format_action_name(action_name)}'
            action_label = tk.Label(
                frame,
                text=action_text,
                font=action_font,
                bg='#2b2b2b',
                fg='#e0e0e0',
                anchor='w'
            )
            action_label.pack(pady=3, fill='x')

        # Separator
        separator = tk.Frame(frame, height=1, bg='#555555')
        separator.pack(fill='x', pady=10)

        # Cancel instruction
        cancel_font = tkfont.Font(family='Segoe UI', size=9)
        cancel = tk.Label(
            frame,
            text='ESC to cancel',
            font=cancel_font,
            bg='#2b2b2b',
            fg='#888888'
        )
        cancel.pack()

    def _format_action_name(self, action_name):
        """Format action name for display."""
        # Convert "action_a" to "Action A"
        return action_name.replace('_', ' ').title()

    def _center_window(self):
        """Center the window on screen."""
        self.window.update_idletasks()
        width = self.window.winfo_width()
        height = self.window.winfo_height()
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()

        x = (screen_width - width) // 2
        y = (screen_height - height) // 2

        self.window.geometry(f'+{x}+{y}')

    def show(self):
        """Request to show the overlay (thread-safe)."""
        self._show_requested = True
        self._hide_requested = False

    def hide(self):
        """Request to hide the overlay (thread-safe)."""
        self._hide_requested = True
        self._show_requested = False

    def _do_show(self):
        """Actually show the window (must be called from main thread)."""
        if not self.visible:
            self.window.deiconify()
            self.window.lift()
            self.window.focus_force()
            self.visible = True

    def _do_hide(self):
        """Actually hide the window (must be called from main thread)."""
        if self.visible:
            self.window.withdraw()
            self.visible = False

    def process_events(self):
        """Process Tkinter events and handle show/hide requests (call from main loop)."""
        if self.root:
            # Handle show/hide requests from other threads
            if self._show_requested:
                self._do_show()
                self._show_requested = False

            if self._hide_requested:
                self._do_hide()
                self._hide_requested = False

            # Process Tkinter events
            self.root.update()
