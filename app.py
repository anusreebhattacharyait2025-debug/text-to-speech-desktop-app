"""
Text-to-Speech Desktop App
A Tkinter desktop application that converts typed text into speech.

Speech generation uses edge-tts (internet required).
Audio playback uses pygame.
"""
import asyncio
import os
import tempfile
import threading
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

try:
    import edge_tts
    import pygame
except ImportError as exc:
    raise SystemExit(
        "Missing dependency. Run: pip install -r requirements.txt\n"
        f"Details: {exc}"
    )

VOICES = {
    "English (US) - Female": "en-US-AriaNeural",
    "English (US) - Male": "en-US-GuyNeural",
    "English (UK) - Female": "en-GB-SoniaNeural",
    "English (UK) - Male": "en-GB-RyanNeural",
    "Hindi - Female": "hi-IN-SwaraNeural",
    "Hindi - Male": "hi-IN-MadhurNeural",
}

class TextToSpeechApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Text-to-Speech Desktop App")
        self.root.geometry("760x620")
        self.root.minsize(520, 480)
        self.root.configure(bg="#f3f5f9")
        self.audio_path = None
        self.temp_path = os.path.join(tempfile.gettempdir(), "tts_output.mp3")
        self.busy = False

        try:
            pygame.mixer.init()
        except pygame.error as exc:
            messagebox.showerror("Audio Error", f"Could not initialize audio: {exc}")

        self._build_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

    def _build_ui(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", padding=8, font=("Arial", 10))
        style.configure("TLabel", background="#f3f5f9", font=("Arial", 10))
        style.configure("Title.TLabel", font=("Arial", 20, "bold"))
        style.configure("TCombobox", padding=5)

        container = ttk.Frame(self.root, padding=18)
        container.pack(fill="both", expand=True)

        ttk.Label(container, text="Text-to-Speech Studio",
                  style="Title.TLabel").pack(anchor="w")
        ttk.Label(container, text="Type or paste text, choose a voice, and generate speech."
                  ).pack(anchor="w", pady=(4, 14))

        ttk.Label(container, text="Enter your text:").pack(anchor="w")
        self.text_box = tk.Text(container, height=11, wrap="word",
                                font=("Arial", 11), relief="solid", bd=1)
        self.text_box.pack(fill="both", expand=True, pady=(5, 12))
        self.text_box.insert("1.0", "Hello! Welcome to the Text-to-Speech Desktop App.")

        settings = ttk.LabelFrame(container, text="Speech Settings", padding=10)
        settings.pack(fill="x", pady=(0, 12))

        ttk.Label(settings, text="Voice:").grid(row=0, column=0, sticky="w", padx=4, pady=5)
        self.voice_var = tk.StringVar(value="English (US) - Female")
        voice_menu = ttk.Combobox(settings, textvariable=self.voice_var,
                                  values=list(VOICES.keys()), state="readonly", width=25)
        voice_menu.grid(row=0, column=1, sticky="ew", padx=4, pady=5)

        ttk.Label(settings, text="Speed:").grid(row=1, column=0, sticky="w", padx=4, pady=5)
        self.speed_var = tk.IntVar(value=0)
        ttk.Scale(settings, from_=-50, to=50, variable=self.speed_var,
                  orient="horizontal").grid(row=1, column=1, sticky="ew", padx=4)
        self.speed_label = ttk.Label(settings, text="0%")
        self.speed_label.grid(row=1, column=2, padx=4)
        self.speed_var.trace_add("write", self._update_speed_label)

        ttk.Label(settings, text="Volume:").grid(row=2, column=0, sticky="w", padx=4, pady=5)
        self.volume_var = tk.IntVar(value=0)
        ttk.Scale(settings, from_=-50, to=50, variable=self.volume_var,
                  orient="horizontal").grid(row=2, column=1, sticky="ew", padx=4)
        self.volume_label = ttk.Label(settings, text="0%")
        self.volume_label.grid(row=2, column=2, padx=4)
        self.volume_var.trace_add("write", self._update_volume_label)
        settings.columnconfigure(1, weight=1)

        buttons = ttk.Frame(container)
        buttons.pack(fill="x")
        ttk.Button(buttons, text="Generate & Play", command=self.generate_speech).pack(side="left", padx=(0, 6))
        ttk.Button(buttons, text="Pause", command=self.pause_audio).pack(side="left", padx=6)
        ttk.Button(buttons, text="Resume", command=self.resume_audio).pack(side="left", padx=6)
        ttk.Button(buttons, text="Stop", command=self.stop_audio).pack(side="left", padx=6)
        ttk.Button(buttons, text="Save Audio", command=self.save_audio).pack(side="left", padx=6)

        self.status_var = tk.StringVar(value="Ready")
        ttk.Label(container, textvariable=self.status_var).pack(anchor="w", pady=(12, 0))

    def _update_speed_label(self, *_):
        self.speed_label.config(text=f"{self.speed_var.get():+d}%")

    def _update_volume_label(self, *_):
        self.volume_label.config(text=f"{self.volume_var.get():+d}%")

    def generate_speech(self):
        text = self.text_box.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Input Required", "Please enter some text first.")
            return
        if self.busy:
            messagebox.showinfo("Please Wait", "Speech is already being generated.")
            return
        self.busy = True
        self.status_var.set("Generating speech... Please wait.")
        threading.Thread(target=self._generate_worker, args=(text,), daemon=True).start()

    def _generate_worker(self, text):
        try:
            voice = VOICES[self.voice_var.get()]
            rate = f"{int(self.speed_var.get()):+d}%"
            volume = f"{int(self.volume_var.get()):+d}%"
            asyncio.run(self._save_speech(text, voice, rate, volume))
            self.root.after(0, self._play_generated)
        except Exception as exc:
            self.root.after(0, lambda: messagebox.showerror("Generation Error", str(exc)))
            self.root.after(0, lambda: self.status_var.set("Could not generate speech. Check internet connection."))
        finally:
            self.busy = False

    async def _save_speech(self, text, voice, rate, volume):
        communicate = edge_tts.Communicate(text, voice, rate=rate, volume=volume)
        await communicate.save(self.temp_path)

    def _play_generated(self):
        self.audio_path = self.temp_path
        try:
            pygame.mixer.music.load(self.audio_path)
            pygame.mixer.music.play()
            self.status_var.set("Playing generated speech.")
        except pygame.error as exc:
            messagebox.showerror("Playback Error", str(exc))
            self.status_var.set("Audio generated, but playback failed.")

    def pause_audio(self):
        try:
            pygame.mixer.music.pause()
            self.status_var.set("Playback paused.")
        except pygame.error:
            self.status_var.set("No audio is loaded.")

    def resume_audio(self):
        try:
            pygame.mixer.music.unpause()
            self.status_var.set("Playback resumed.")
        except pygame.error:
            self.status_var.set("No audio is loaded.")

    def stop_audio(self):
        try:
            pygame.mixer.music.stop()
            self.status_var.set("Playback stopped.")
        except pygame.error:
            self.status_var.set("No audio is loaded.")

    def save_audio(self):
        if not self.audio_path or not os.path.exists(self.audio_path):
            messagebox.showwarning("No Audio", "Generate speech before saving.")
            return
        destination = filedialog.asksaveasfilename(
            defaultextension=".mp3",
            filetypes=[("MP3 audio", "*.mp3")],
            title="Save Speech Audio"
        )
        if destination:
            try:
                import shutil
                shutil.copy2(self.audio_path, destination)
                self.status_var.set(f"Audio saved: {os.path.basename(destination)}")
                messagebox.showinfo("Saved", "Audio file saved successfully.")
            except OSError as exc:
                messagebox.showerror("Save Error", str(exc))

    def close_app(self):
        try:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except pygame.error:
            pass
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = TextToSpeechApp(root)
    root.mainloop()
