import sounddevice as sd
import scipy.io.wavfile as wav
from customtkinter import *
from time import sleep

FS = 44100
SECONDS = 5


def start_record():
    button_record.configure(True,text="Запис триває")
    window.update()
    sleep(1)
    print("Запис почався")

    data = sd.rec(
        int(SECONDS * FS),
        samplerate=FS,
        channels=1,
        dtype='int16'
    )

    sd.wait()
    wav.write("sound.wav", FS, data)
    print("Завершено")


def play_sound():
    sample_rate, new_data = wav.read("sound.wav")
    sd.play(new_data, sample_rate)
    sd.wait()
    print("Відтворення завершено")


window = CTk()

window.geometry("400x200")
window.title("Task2")
window.configure(fg_color="navy")


button_record = CTkButton(
    window,
    width=380,
    text="Почати запис",
    command=start_record
)
button_record.pack(pady=10)


button_play = CTkButton(
    window,
    width=380,
    text="Відтворити",
    command=play_sound
)
button_play.pack(pady=10)

window.mainloop()