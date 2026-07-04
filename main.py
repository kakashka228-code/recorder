import sounddevice as sd
import scipy.io.wavfile as wav
from customtkinter import*

FS = 44100
SECONDS = 5

print("Запис почався")
data = sd.rec(int(SECONDS * FS), samplerate=FS , channels=1, dtype="int16")

sd.wait
wav.write("sound.wav", FS, data)
print("Запис завершено")

sample_rate, new_data = wav.read("sound.wav")
sd.play(new_data, 44100)
sd.wait()
print("відтворення завершено")


window = CTk()
window.geometry("600x400")
rec_btn = CTkButton(window, text='запис', command=record)
play_btn = CTkButton(window, text="відтворити", command=start_sound)
window.mainloop()
