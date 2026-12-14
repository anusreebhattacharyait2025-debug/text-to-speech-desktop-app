# Text-to-Speech Desktop App

A Python desktop application that converts user-entered text into speech using a Tkinter graphical interface.

## Features
- Text entry area
- Speech generation and playback
- Pause, resume and stop controls
- Save generated speech as an MP3 file
- Multiple English and Hindi neural voices
- Adjustable speech speed and volume
- Input validation and error messages
- Resizable desktop window

## Technology
- Python 3.10 or newer
- Tkinter (GUI; included with most Python installations)
- edge-tts (online text-to-speech generation)
- pygame (audio playback)

## Installation
1. Install Python 3.10+.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Run the app:

   ```bash
   python app.py
   ```

## How to use
1. Enter or paste text in the text box.
2. Select a voice.
3. Adjust speed and volume if needed.
4. Select **Generate & Play**. An internet connection is required for speech generation.
5. Use Pause, Resume or Stop during playback.
6. Select **Save Audio** to save the generated MP3.

## Notes and limitations
- Speech generation uses the online edge-tts service, so internet access is required.
- Audio playback requires a working audio output device.
- This is a desktop Tkinter application. It is resizable, but it is not a native mobile app.
- The app does not require a training dataset because it converts real-time user text into speech.

## Project structure
- `app.py` — main application source code
- `requirements.txt` — Python dependencies
- `TESTING_CHECKLIST.md` — manual test plan
- `PROJECT_REPORT.md` — project documentation/report

## Testing
Follow `TESTING_CHECKLIST.md`. Record the actual result on the computer where the app is run. Do not mark tests as passed until they have been performed.
