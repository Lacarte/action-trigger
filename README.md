# Quick Action Launcher

A lightweight Windows hotkey launcher that triggers custom actions via a visual overlay menu with system tray feedback.

## Features

- **Hotkey Sequence Detection**: Press Left Ctrl 4 times within 0.8s gaps
- **Visual Feedback**: System tray icon changes color with each press (Gray → Blue → Yellow → Orange → Green)
- **Action Overlay Menu**: Beautiful overlay appears after sequence completion
- **Quick Actions**: Execute actions with single key press (A, B, etc.)
- **Easy Cancellation**: Press ESC anytime to cancel
- **Extensible**: Easy to add custom actions

## Quick Start

### 1. Initial Setup

Run the setup script to create a virtual environment and install dependencies:

```bash
setup.bat
```

This will:
- Check Python installation
- Create a virtual environment (`venv/`)
- Install all required packages
- Verify installation

### 2. Run the Launcher

Double-click `runner.bat` or run:

```bash
runner.bat
```

### 3. Use the Launcher

1. Press **Left Ctrl** 4 times quickly (max 0.8s gap between presses)
2. Watch the system tray icon change colors:
   - **Gray** - Idle state
   - **Light Blue** - 1 Ctrl press detected
   - **Yellow** - 2 Ctrl presses detected
   - **Orange** - 3 Ctrl presses detected
   - **Green** - Ready! (4 presses, overlay shown)
3. When overlay appears, press:
   - **A** - Execute Action A
   - **B** - Execute Action B
   - **ESC** - Cancel
4. To exit the launcher, press **Ctrl+C** in the console

## Requirements

- **Python 3.7+**
- **Windows OS** (for system tray and overlay)

Dependencies (auto-installed by `setup.bat`):
- `pynput` - Keyboard event monitoring
- `pystray` - System tray icon
- `Pillow` - Icon generation

## Project Structure

```
action-trigger/
├── setup.bat                    # Setup script (creates venv, installs deps)
├── runner.bat                   # Launcher script (runs the program)
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── plan.md                      # Original design plan
│
├── quick_launcher/              # Main package
│   ├── __init__.py              # Package initialization
│   ├── config.py                # Configuration settings
│   ├── actions.py               # Action definitions
│   ├── tray.py                  # System tray manager
│   ├── hotkey_listener.py       # Keyboard event handler
│   ├── overlay.py               # Action picker UI
│   ├── main.py                  # Entry point
│   ├── generate_icons.py        # Icon generator
│   ├── requirements.txt         # Package dependencies
│   ├── README.md                # Package documentation
│   └── icons/                   # Generated tray icons
│       ├── icon-idle.png
│       ├── icon-1.png
│       ├── icon-2.png
│       ├── icon-3.png
│       └── icon-ready.png
│
└── venv/                        # Virtual environment (created by setup.bat)
```

## Configuration

Edit [quick_launcher/config.py](quick_launcher/config.py) to customize:

```python
CONFIG = {
    "trigger_key": "ctrl_l",        # Which key to track
    "trigger_count": 4,              # Number of presses needed
    "time_window": 4.0,              # Total time window (seconds)
    "gap_timeout": 0.8,              # Max gap between presses (seconds)
    "action_timeout": 3.0,           # Overlay auto-hide timeout (seconds)
    "actions": {
        "a": "action_a",             # Key 'a' triggers action_a
        "b": "action_b",             # Key 'b' triggers action_b
    }
}
```

## Adding Custom Actions

### 1. Define Action Function

Edit [quick_launcher/actions.py](quick_launcher/actions.py):

```python
def action_c():
    """Your custom action."""
    print("Custom action C triggered!")
    # Add your custom logic here
    # Examples:
    # - Open applications
    # - Run scripts
    # - Execute system commands
    # - Copy text to clipboard
    # - etc.

ACTIONS = {
    "action_a": action_a,
    "action_b": action_b,
    "action_c": action_c,  # Add your action
}
```

### 2. Map to Keyboard Key

Edit [quick_launcher/config.py](quick_launcher/config.py):

```python
"actions": {
    "a": "action_a",
    "b": "action_b",
    "c": "action_c",  # Map key 'c' to action_c
}
```

### 3. Restart Launcher

Stop and restart `runner.bat` to apply changes.

## Advanced Usage

### Running from Command Line

```bash
# Activate virtual environment
venv\Scripts\activate.bat

# Run the launcher
python -m quick_launcher.main
```

### Regenerating Icons

If you want to customize icon colors, edit `quick_launcher/generate_icons.py` and run:

```bash
venv\Scripts\activate.bat
cd quick_launcher
python generate_icons.py
```

## Troubleshooting

### "Python is not installed or not in PATH"
- Install Python from https://python.org/downloads/
- During installation, check "Add Python to PATH"

### "Virtual environment not found"
- Run `setup.bat` first before using `runner.bat`

### "Dependencies not installed"
- Run `setup.bat` again to reinstall dependencies

### Tray icon not showing
- Check system tray settings in Windows
- Look for hidden icons in the system tray overflow area

### Overlay not appearing
- Ensure you're pressing Left Ctrl (not Right Ctrl)
- Keep gaps between presses under 0.8 seconds
- Check for error messages in console

### Actions not executing
- Verify action is defined in `actions.py`
- Verify key mapping in `config.py`
- Check console for error messages

## License

This project is provided as-is for personal use.

## Author

Built following the plan in [plan.md](plan.md)
