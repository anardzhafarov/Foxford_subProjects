import tkinter

import pygame.mixer
pygame.mixer.init()
music = pygame.mixer.music.load("sample-12s.mp3")
pygame.mixer.music.set_volume(0.0)
pygame.mixer.music.play(-1)

def change_volume(value):
    pygame.mixer.music.set_volume(float(value) / 100)

    if int(value) <= 33:
        root.config(bg="green")
    elif int(value) > 33 and int(value) <= 66:
        root.config(bg="yellow")
    else:
        root.config(bg="red")

    label.config(text=f"Volume: {value}")

root = tkinter.Tk()
root.title("VolumeChanger")
root.geometry("400x200")
root.config(bg="green")

label = tkinter.Label(root, text="Volume: 0")
label.pack(pady=10)

slider = tkinter.Scale(root, from_=0, to=100, orient="horizontal", command=lambda value: change_volume(value))
slider.pack()

root.mainloop()