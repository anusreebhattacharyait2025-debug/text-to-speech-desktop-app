# Testing Checklist

Record the result after running the application on the target computer.

| Test | Steps | Expected result | Actual result |
|---|---|---|---|
| Launch | Run `python app.py` | Main window opens | Not yet tested |
| Empty input | Clear text and select Generate & Play | Warning asks for text | Not yet tested |
| Normal text | Enter a short sentence and generate | Speech is generated and plays | Not yet tested |
| Long text | Enter multiple paragraphs | Speech generation completes or shows a useful error | Not yet tested |
| Voice selection | Choose another listed voice and generate | Selected voice is used | Not yet tested |
| Speed control | Change speed and generate | Speech rate changes | Not yet tested |
| Volume control | Change volume and generate | Generated speech volume changes | Not yet tested |
| Pause/resume | Generate, pause, then resume | Playback pauses and resumes | Not yet tested |
| Stop | Generate and select Stop | Playback stops | Not yet tested |
| Save MP3 | Generate and save audio | MP3 file is saved at selected location | Not yet tested |
| No internet | Disable internet and generate | Error is shown; app remains open | Not yet tested |

**Important:** Update “Actual result” with your own observed results after testing. These tests have not been pre-marked as passed.
