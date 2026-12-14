# MINOR PROJECT REPORT
## Text-to-Speech Desktop App

**Student Name:** ____________Anusree Bhattacharya______________  
**Roll Number:** ___________73 in college_______________  
**College:** ___________________Netaji subhas_engeering college__________  
**Department:** _______________information Technology_____________  
**Project Guide:** ____________tevhglobal_____________  
**Academic Session:** __________2026-2027____________

## 1. Abstract
The Text-to-Speech Desktop App is a Python-based desktop application that converts text entered by a user into audible speech. It provides a graphical interface built with Tkinter. Users can select a voice, adjust speech speed and volume, play the generated speech, pause or resume playback, stop playback, and save the result as an MP3 file.

## 2. Objective
The main objective is to convert text input into audible speech through a simple desktop application.

## 3. Tools and Technologies
- Python
- Tkinter for the desktop graphical user interface
- edge-tts for text-to-speech generation
- pygame for audio playback
- VS Code or PyCharm as the development environment

## 4. Dataset Details
A training dataset is not required. The application accepts real-time text entered by the user. Sample text may be used for testing.

## 5. System Design and Methodology
1. The user launches the desktop application.
2. The user enters text in the input area.
3. The user selects a voice and adjusts speed and volume.
4. The application validates that the text is not empty.
5. The text and speech settings are sent to the text-to-speech service.
6. The generated MP3 audio is loaded for playback.
7. The user can pause, resume, stop, or save the audio.

## 6. Main Features
- Text input field
- Text-to-speech conversion
- Play, pause, resume and stop controls
- Voice selection
- Speed and volume settings
- Save audio in MP3 format
- Basic validation and error handling

## 7. Architecture
**User Text and Settings → Tkinter GUI → edge-tts Service → MP3 Audio File → pygame Playback / Save Audio**

## 8. Installation and Execution
Install dependencies using `python -m pip install -r requirements.txt`, then run `python app.py`. Internet access is required to generate speech.

## 9. Testing
The manual test plan is provided in `TESTING_CHECKLIST.md`. Tests must be executed on the target computer and the actual outcomes recorded before final submission.

## 10. Limitations
- Internet access is required for speech generation.
- Playback depends on the computer's audio device.
- The project is a desktop application, not a native mobile application.
- Voice availability depends on the online TTS service.

## 11. Future Enhancements
- Add more languages and voices.
- Add speech recognition for voice input.
- Add a history of generated text and audio.
- Add offline text-to-speech support.

## 12. Conclusion
The project demonstrates how Python GUI programming and a text-to-speech service can be combined to convert user-entered text into audible speech. It provides a straightforward interface and basic audio controls.
