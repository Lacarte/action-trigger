# Quick Action Launcher

A lightweight hotkey launcher that triggers actions via a visual overlay menu.

## Features

- **Hotkey Sequence**: Press **Left Ctrl** 4 times (within 0.8s gaps)
- **Visual Feedback**: System tray icon changes color with each press
  - Gray → Light Blue → Yellow → Orange → Green (ready)
- **Action Menu**: Overlay appears after 4th Ctrl press
- **Quick Actions**: Press A or B to trigger actions
- **Cancel**: Press ESC to cancel

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Generate icons (if not already done):
```bash
python generate_icons.py
```

## Usage

Run the launcher:
```bash
python -m quick_launcher.main
```

Or use the runner:
```bash
python run.py
```

## How It Works

1. Press **Left Ctrl** quickly 4 times
2. Watch the system tray icon change colors
3. After 4th press, the action menu appears
4. Press **A** or **B** to execute an action
5. Press **ESC** to cancel

## Configuration

Edit [config.py](config.py) to customize:
- Trigger key and count
- Timing windows
- Action mappings

## Extending Actions

Add new actions in [actions.py](actions.py):

```python
def action_c():
    print("C triggered!")

ACTIONS = {
    "action_a": action_a,
    "action_b": action_b,
    "action_c": action_c,  # Add new action
}
```

Update [config.py](config.py):

```python
"actions": {
    "a": "action_a",
    "b": "action_b",
    "c": "action_c",  # Add mapping
}
```

## Architecture

```
quick_launcher/
├── main.py              - Entry point
├── hotkey_listener.py   - Keyboard tracking
├── overlay.py           - Action menu UI
├── tray.py              - System tray icon
├── actions.py           - Action definitions
├── config.py            - Settings
└── icons/               - Tray icon states
```

## Requirements

- Python 3.7+
- pynput 1.7.6+
- pystray 0.19.5+
- Pillow 10.0.0+
