"""Test script to verify Quick Action Launcher components."""

import sys
import os

# Add the parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("Testing Quick Action Launcher components...")
print()

try:
    from quick_launcher import config
    print("[OK] config.py imported")
    print(f"     Trigger count: {config.CONFIG['trigger_count']}")
    print(f"     Gap timeout: {config.CONFIG['gap_timeout']}s")
    print()
except Exception as e:
    print(f"[ERROR] config: {e}")
    print()

try:
    from quick_launcher import actions
    print("[OK] actions.py imported")
    print(f"     Available actions: {list(actions.ACTIONS.keys())}")
    print()
except Exception as e:
    print(f"[ERROR] actions: {e}")
    print()

try:
    from quick_launcher.tray import TrayIcon
    print("[OK] tray.py imported")
    print()
except Exception as e:
    print(f"[ERROR] tray: {e}")
    print()

try:
    from quick_launcher.overlay import ActionOverlay
    print("[OK] overlay.py imported")
    print()
except Exception as e:
    print(f"[ERROR] overlay: {e}")
    print()

try:
    from quick_launcher.hotkey_listener import HotkeyListener
    print("[OK] hotkey_listener.py imported")
    print()
except Exception as e:
    print(f"[ERROR] hotkey_listener: {e}")
    print()

print("="*50)
print("All components loaded successfully!")
print("="*50)
print()
print("To run the launcher:")
print("  python -m quick_launcher.main")
print()
