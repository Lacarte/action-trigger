"""Main entry point for Quick Action Launcher."""

import time
from .tray import TrayIcon
from .overlay import ActionOverlay
from .hotkey_listener import HotkeyListener


def main():
    """Initialize and run the Quick Action Launcher."""
    print("Starting Quick Action Launcher...")
    print("Press Ctrl (left) 4 times within 0.8s gaps to trigger action menu")
    print("Press ESC to cancel the action menu")
    print()

    # Initialize components
    tray_icon = TrayIcon()
    overlay = ActionOverlay()
    listener = HotkeyListener(tray_icon, overlay)

    # Start tray icon in background thread
    tray_icon.start()
    print("System tray icon started")

    # Start keyboard listener
    keyboard_listener = listener.start()
    print("Keyboard listener started")
    print()
    print("Ready! Watch the system tray icon for visual feedback.")
    print()

    try:
        # Main loop - keep processing Tkinter events and checking timeouts
        while True:
            overlay.process_events()
            listener.check_timeout()  # Check for sequence timeout
            time.sleep(0.01)  # Small delay to prevent CPU spinning

    except KeyboardInterrupt:
        print("\nShutting down...")
        keyboard_listener.stop()
        tray_icon.stop()


if __name__ == '__main__':
    main()
