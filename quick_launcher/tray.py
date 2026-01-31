"""System tray icon management."""

import os
from threading import Thread
from PIL import Image
import pystray


class TrayIcon:
    """Manages the system tray icon with state-based visuals."""

    def __init__(self):
        self.icon = None
        self.state = 0
        self.icons_dir = os.path.join(os.path.dirname(__file__), 'icons')
        self.icon_images = self._load_icons()

    def _load_icons(self):
        """Load all icon images."""
        return {
            0: Image.open(os.path.join(self.icons_dir, 'icon-idle.png')),
            1: Image.open(os.path.join(self.icons_dir, 'icon-1.png')),
            2: Image.open(os.path.join(self.icons_dir, 'icon-2.png')),
            3: Image.open(os.path.join(self.icons_dir, 'icon-3.png')),
            4: Image.open(os.path.join(self.icons_dir, 'icon-ready.png')),
        }

    def set_state(self, state):
        """Update the tray icon to reflect the current state.

        Args:
            state: Integer 0-4 representing current state
        """
        if state < 0 or state > 4:
            return

        self.state = state
        if self.icon:
            self.icon.icon = self.icon_images[state]

    def _on_quit(self, icon, item):
        """Handle quit menu item."""
        icon.stop()

    def run(self):
        """Start the tray icon (blocking call)."""
        menu = pystray.Menu(
            pystray.MenuItem('Quit', self._on_quit)
        )

        self.icon = pystray.Icon(
            'quick_launcher',
            self.icon_images[0],
            'Quick Action Launcher',
            menu
        )

        self.icon.run()

    def start(self):
        """Start the tray icon in a separate thread."""
        thread = Thread(target=self.run, daemon=True)
        thread.start()
        return thread

    def stop(self):
        """Stop the tray icon."""
        if self.icon:
            self.icon.stop()
