# Boxing Training Generator

A multi-threaded command-line utility designed to provide randomized boxing combinations and defensive cues for solo training or coaching. It simulates realistic boxing patterns through multiple training modes and mandatory timing validation.

## Description

The Boxing Training Generator assists athletes and coaches by generating punch sequences and defensive movements. It features four distinct modes ranging from basic random combinations to complex tactical drills. The tool uses a threaded architecture to allow simultaneous timer-based updates and manual user interaction, ensuring a seamless training flow.

## Features

- **Four Training Modes**:
  - **Normal**: Randomized punch sequences.
  - **Combo**: Realistic boxing combinations with weighted probabilities (Optimal: 10s).
  - **Combo + Common Defense**: Combinations paired with basic coach cues (Optimal: 18s).
  - **Combo + All Tactical**: High-intensity drills featuring 40+ defensive and tactical cues (Optimal: 22s).
- **Mandatory Input Validation**: Users must specify a refresh interval (minimum 3 seconds) before starting the session to ensure a consistent pace.
- **Dynamic Mid-Session Control**: Change the training intensity on the fly without stopping the workout.
- **Silent UI**: Error messages are suppressed to maintain a clean and focused terminal environment.
- **Automatic Buffer Flushing**: Prevents accidental skipping of combinations by clearing excess keystrokes between menu transitions.

## Requirements

- Python 3.x
- Windows OS (Required for `msvcrt` keyboard input handling)

## Installation

1. Clone or download the repository.
2. Ensure Python is installed on your system.

## Usage

1. Run the script:
   ```bash
   python BoxNumGenerator.py
   ```
2. Select a training mode (1-4).
3. Enter a valid refresh time (at least 3 seconds).
4. **Controls**:
   - `[ENTER]`: Manually generate a new combination.
   - `[SPACE]`: Pause or resume the generator.
   - `[T]`: Change the refresh time during the session.
   - `[C]`: Clear the screen while keeping the mode header visible.
   - `[ESC]`: Stop the current session and return to the restart prompt.

## Technical Details

### Combination Logic
The generator uses specific algorithms for "Boxing Combo" modes to prevent unrealistic repeating patterns. It limits consecutive backhand punches and prioritizes foundational strikes (1, 2, 3) to mimic real-world boxing flow.

### Hotkey Logic
The interface is non-blocking. The timer continues to track intervals even while the user is interacting with manual controls, provided the "Pause" mode is not engaged.

## License

This project is for personal use and educational purposes.
