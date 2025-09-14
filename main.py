from gtts import gTTS
import os

# Ask the user for text input
text = input("Enter the text you want to convert to speech: ")


# Convert text to speech
tts = gTTS(text=text, lang="en")

# Save the audio file
tts.save("demo.mp3")

# Play the file on Windows
os.system("start demo.mp3")