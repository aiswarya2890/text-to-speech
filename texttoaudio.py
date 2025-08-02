from gtts import gTTS
import os
value="The gTTS object converts text to speech using the selected language code,saves the audio temporarily, and sends it as a downloadable MP3 file"
output=gTTS(text=value,lang='en',slow=False)
output.save('output.mp4')
os.system('start output.mp4')