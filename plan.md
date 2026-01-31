# Revised Plan: Quick Action Launcher v1

---

## What We're Building

A hotkey launcher that:
1. Tracks **4x Ctrl Left** presses within **4 seconds**
2. Shows **visual feedback** in system tray for each Ctrl press (icon color changes)
3. On 4th Ctrl → displays **action picker overlay** with letters (A, B, etc.)
4. User presses a letter → executes mapped action (for now just prints)
5. ESC or timeout → cancels

---

## Architecture

```
quick_launcher/
├── main.py                 # Entry point
├── hotkey_listener.py      # Tracks Ctrl sequence + letter press
├── overlay.py              # Shows action picker (A, B letters)
├── tray.py                 # System tray with color-changing icon
├── actions.py              # Action definitions (print for now)
├── config.py               # Settings (timing, key mappings)
├── icons/
│   ├── icon-idle.png       # Default gray/white
│   ├── icon-1.png          # 1 Ctrl - light color
│   ├── icon-2.png          # 2 Ctrl - medium color
│   ├── icon-3.png          # 3 Ctrl - bright color
│   └── icon-ready.png      # 4 Ctrl - green/ready
└── requirements.txt
```

---

## State Machine

```
[IDLE] ──Ctrl──► [1_CTRL] ──Ctrl──► [2_CTRL] ──Ctrl──► [3_CTRL] ──Ctrl──► [READY]
   ▲                │                   │                  │                 │
   │                │                   │                  │                 │
   │◄──timeout──────┴───────────────────┴──────────────────┘                 │
   │                                                                         │
   │◄──────────────────────ESC or timeout────────────────────────────────────┤
   │                                                                         │
   │                                                          [A pressed] ──► Execute A ──► [IDLE]
   │                                                          [B pressed] ──► Execute B ──► [IDLE]
```

---

## Module Breakdown

### 1. `config.py`

```python
CONFIG = {
    "trigger_key": "ctrl_l",           # Which key to track
    "trigger_count": 4,                 # How many presses
    "time_window": 4.0,                 # Seconds allowed
    "gap_timeout": 0.8,                 # Max gap between presses (like your 0.7)
    "action_timeout": 3.0,              # How long overlay stays before auto-cancel
    "actions": {
        "a": "action_a",
        "b": "action_b",
    }
}
```

### 2. `actions.py`

Simple action registry — just prints for now, easy to extend later.

```python
def action_a():
    print("A triggered!")

def action_b():
    print("B triggered!")

ACTIONS = {
    "action_a": action_a,
    "action_b": action_b,
}
```

### 3. `tray.py`

- Uses `pystray` (or PyQt if you prefer matching your existing code)
- Exposes method: `set_state(n)` where n = 0-4
  - 0 = idle icon
  - 1-3 = progressive colors
  - 4 = ready (green)
- Menu: "Exit" only for now

### 4. `hotkey_listener.py`

Core logic — adapted from your working code:

```
State:
  - key_sequence: list of timestamps for Ctrl presses
  - state: IDLE | READY
  - last_key_time: float

on_press(key):
  current_time = now()
  
  # Reset if gap too long
  if current_time - last_key_time > gap_timeout:
      reset_sequence()
  
  if key == ctrl_l:
      key_sequence.append(current_time)
      update_tray_icon(len(key_sequence))
      
      if len(key_sequence) >= trigger_count:
          state = READY
          show_overlay()
  
  elif state == READY and key is letter:
      if letter in actions:
          hide_overlay()
          execute_action(letter)
          reset_sequence()
  
  elif key == ESC:
      hide_overlay()
      reset_sequence()
  
  last_key_time = current_time

reset_sequence():
  key_sequence = []
  state = IDLE
  update_tray_icon(0)
```

### 5. `overlay.py`

Floating window showing available actions:

```
┌─────────────────────┐
│                     │
│   [A] Action A      │
│   [B] Action B      │
│                     │
│   ESC to cancel     │
└─────────────────────┘
```

- Tkinter `Toplevel` with `overrideredirect(True)`
- Always on top
- Semi-transparent dark background
- Centered on screen (or at cursor)
- Auto-hide after `action_timeout` seconds

### 6. `main.py`

```python
def main():
    # Init tray (threaded)
    # Init overlay (hidden)
    # Start keyboard listener
    # Keep alive
```

---

## Tray Icon States

| Ctrl Count | Icon | Color Suggestion |
|------------|------|------------------|
| 0 (idle) | `icon-idle.png` | Gray |
| 1 | `icon-1.png` | Light blue |
| 2 | `icon-2.png` | Yellow |
| 3 | `icon-3.png` | Orange |
| 4 (ready) | `icon-ready.png` | Green |

---

## Flow Example

```
User presses: Ctrl
  → Tray icon: light blue
  → Sequence: [t1]

User presses: Ctrl (within 0.8s)
  → Tray icon: yellow
  → Sequence: [t1, t2]

User presses: Ctrl (within 0.8s)
  → Tray icon: orange
  → Sequence: [t1, t2, t3]

User presses: Ctrl (within 0.8s)
  → Tray icon: green
  → Overlay appears with A, B options
  → State: READY

User presses: A
  → Print "A triggered!"
  → Overlay hides
  → Tray icon: gray
  → State: IDLE
```

---

## Vibe Coding Order

| Phase | Module | What to Test |
|-------|--------|--------------|
| 1 | `config.py` | Just a dict, instant |
| 2 | `actions.py` | Call functions manually, see prints |
| 3 | `tray.py` | Icon appears, `set_state()` changes icon |
| 4 | `hotkey_listener.py` | Ctrl tracking works, prints state changes |
| 5 | Wire tray + listener | Tray icon updates on each Ctrl |
| 6 | `overlay.py` | Show/hide manually, looks decent |
| 7 | Wire overlay + listener | Overlay appears on 4th Ctrl |
| 8 | Letter detection | A/B presses trigger actions |
| 9 | Polish | ESC cancel, timeout, edge cases |

---

## Dependencies

```
pynput>=1.7.6
pystray>=0.19.5
Pillow>=10.0.0
```

Or if you want to match your existing PyQt approach:
```
pynput>=1.7.6
PyQt6>=6.5.0
```

---

## Decision Point

1. **pystray** (simpler, lighter) or **PyQt** (matches your existing code)?
2. **Start Phase 1-2** (config + actions)?

Let me know and I'll generate the first module.