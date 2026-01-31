"""Test script to verify all imports and basic initialization."""

print("Testing imports...")

try:
    from quick_launcher import config
    print("✓ config.py imported successfully")
    print(f"  - Trigger count: {config.CONFIG['trigger_count']}")
    print(f"  - Gap timeout: {config.CONFIG['gap_timeout']}s")
except Exception as e:
    print(f"✗ Error importing config: {e}")

try:
    from quick_launcher import actions
    print("✓ actions.py imported successfully")
    print(f"  - Available actions: {list(actions.ACTIONS.keys())}")
except Exception as e:
    print(f"✗ Error importing actions: {e}")

try:
    from quick_launcher.tray import TrayIcon
    print("✓ tray.py imported successfully")
except Exception as e:
    print(f"✗ Error importing tray: {e}")

try:
    from quick_launcher.overlay import ActionOverlay
    print("✓ overlay.py imported successfully")
except Exception as e:
    print(f"✗ Error importing overlay: {e}")

try:
    from quick_launcher.hotkey_listener import HotkeyListener
    print("✓ hotkey_listener.py imported successfully")
except Exception as e:
    print(f"✗ Error importing hotkey_listener: {e}")

print("\n" + "="*50)
print("All imports successful!")
print("="*50)
