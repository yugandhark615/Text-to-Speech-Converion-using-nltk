import tkinter as tk
from tkinter import messagebox
from gtts import gTTS
import pygame
import os

def text_to_speech():
    text = text_entry.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Input Error", "Please enter some text.")
        return

    try:
        # Convert text to speech
        tts = gTTS(text=text, lang='en')
        audio_path = "output.mp3"
        tts.save(audio_path)
        
        # Play the audio file
        play_audio(audio_path)
        
        messagebox.showinfo("Success", "Text has been converted to speech and played.")

    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

def play_audio(file_path):
    try:
        # Initialize pygame mixer
        pygame.mixer.init()
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        
        # Wait for the music to finish playing
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        
        # Clean up
        pygame.mixer.music.stop()
        pygame.mixer.quit()

    except Exception as e:
        messagebox.showerror("Playback Error", f"An error occurred during playback: {e}")

# Set up the GUI
root = tk.Tk()
root.title("Text-to-Speech Converter")

# Create widgets
tk.Label(root, text="Enter text to convert to speech:").pack(pady=10)
text_entry = tk.Text(root, height=10, width=50)
text_entry.pack(pady=5)

convert_button = tk.Button(root, text="Convert to Speech", command=text_to_speech)
convert_button.pack(pady=10)

root.mainloop()
