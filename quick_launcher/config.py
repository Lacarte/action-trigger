"""Configuration settings for the Quick Action Launcher."""

CONFIG = {
    "trigger_key": "ctrl_l",           # Which key to track (left Ctrl)
    "trigger_count": 4,                 # How many presses needed
    "sequence_timeout": 3.0,            # Max time to complete entire sequence (seconds) - auto-resets to gray
    "min_press_interval": 0.15,         # Minimum time between valid presses (prevents key repeat) (seconds)
    "max_hold_duration": 0.3,           # Max hold time for valid tap (longer = hold, not tap) (seconds)
    "action_timeout": 3.0,              # How long overlay stays before auto-cancel (seconds)
    "actions": {
        "a": "action_a",
        "b": "action_b",
    }
}
