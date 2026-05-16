from tkinter import Tk, Button, LEFT

import pygame.mixer
pygame.mixer.init()

current_track = 0
playlist = ["sample-3s.mp3", "sample-9s.mp3", "sample-12s.mp3", "sample-15s.mp3"]

pygame.mixer.music.load(playlist[0])

def playorpause():
    if pygame.mixer.music.get_pos() == -1:
        pygame.mixer.music.play()
    elif pygame.mixer.music.get_pos() == True:
        pygame.mixer.music.pause()
    else:
        pygame.mixer.music.unpause()

def previous():
    global current_track
    pygame.mixer.music.unload()
    if current_track - 1 < 0:
        current_track = len(playlist) - 1
    else:
        current_track -= 1
    pygame.mixer.music.load(playlist[current_track])
    pygame.mixer.music.play()

def next():
    global current_track
    pygame.mixer.music.unload()
    if current_track + 1 >= len(playlist):
        current_track = 0
    else:
        current_track += 1
    pygame.mixer.music.load(playlist[current_track])
    pygame.mixer.music.play()

def restart():
    pygame.mixer.music.rewind()

root = Tk()
root.title("Music Player")
root.geometry("300x50")

btn_restart = Button(root, text="Restart", height=2, width=5, command=restart)
btn_restart.pack(side=LEFT, expand=True)

btn_prev = Button(root, text="<<", height=2, width=10, command=previous)
btn_prev.pack(side=LEFT, expand=True)

btn_play = Button(root, text="Play/Pause", height=2, width=10, command=playorpause)
btn_play.pack(side=LEFT, expand=True)

btn_next = Button(root, text=">>", height=2, width=10, command=next)
btn_next.pack(side=LEFT, expand=True)

root.mainloop()