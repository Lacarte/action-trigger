# Changelog

## [1.0.1] - 2026-01-30

### Fixed
- **Thread-safety issue**: Fixed `Unhandled exception in listener callback` error
  - Overlay show/hide now uses thread-safe flag system
  - Keyboard listener can safely request overlay changes from background thread
  - Main loop handles actual Tkinter operations in main thread
- **Long press triggering multiple counts**: Fixed gap timeout interfering with held key detection
  - Update `last_key_time` even when ignoring repeat events
  - Prevents gap timeout from resetting while key is held down
- **Long holds now invalidated**: Holding Ctrl longer than 0.3s doesn't count as a press
  - Added `max_hold_duration` config option (default: 0.3s)
  - On key release, validates hold duration
  - Long holds are removed from sequence automatically

### Changed
- Overlay now uses `_show_requested` and `_hide_requested` flags
- Added `_do_show()` and `_do_hide()` internal methods for actual Tkinter operations
- Enhanced `process_events()` to check and handle pending show/hide requests
- Removed `gap_timeout` - now using only `sequence_timeout` for cleaner behavior

### Improved
- **ESC key now resets at any time**: Pressing ESC cancels the sequence whether building or in READY state
- **Any key resets during sequence**: If building Ctrl sequence (1-3 presses), pressing any non-Ctrl key resets
- **Cleaner state management**: Ctrl presses are ignored when already in READY state
- **Better user feedback**: Accidental key presses during sequence won't cause confusion
- **Long press protection**: Holding Ctrl down counts as single press, not multiple (prevents key repeat)
  - Added `ctrl_is_pressed` flag to track key state
  - Added `min_press_interval` (0.15s) to ignore key repeats
  - Dual protection against both held keys and rapid repeats
- **Total sequence timeout**: Must complete all 4 presses within 3 seconds
  - Added `sequence_timeout` config option (default: 3.0s)
  - Automatically resets icon to gray after 3 seconds of inactivity
  - Background check runs continuously in main loop
  - Prevents stale sequences from staying active

## [1.0.0] - 2026-01-30

### Added
- Initial release
- Hotkey sequence detection (4x Left Ctrl)
- Visual tray icon feedback
- Action overlay menu
- Configurable actions and timing
- Setup and runner batch scripts
