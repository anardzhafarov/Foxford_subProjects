from tkinter import *

import pygame.mixer
pygame.mixer.init()

controls = [0, 0, 0, 0]
sound1 = pygame.mixer.Sound("sample-3s.mp3")
sound2 = pygame.mixer.Sound("sample-9s.mp3")
sound3 = pygame.mixer.Sound("sample-12s.mp3")
sound4 = pygame.mixer.Sound("sample-15s.mp3")

def first():
    global controls
    if controls[0] == 0:
        sound1.play(loops=-1)
        controls[0] = 1
        btn1.configure(bg="red")
    elif controls[0] == 1:
        sound1.stop()
        controls[0] = 0
        btn1.configure(bg="white")

def second():
    global controls
    if controls[1] == 0:
        sound2.play(loops=-1)
        controls[1] = 1
        btn2.configure(bg="green")
    elif controls[1] == 1:
        sound2.stop()
        controls[1] = 0
        btn2.configure(bg="white")

def third():
    global controls
    if controls[2] == 0:
        sound3.play(loops=-1)
        controls[2] = 1
        btn3.configure(bg="blue")
    elif controls[2] == 1:
        sound3.stop()
        controls[2] = 0
        btn3.configure(bg="white")

def fourth():
    global controls
    if controls[3] == 0:
        sound4.play(loops=-1)
        controls[3] = 1
        btn4.configure(bg="purple")
    elif controls[3] == 1:
        sound4.stop()
        controls[3] = 0
        btn4.configure(bg="white")

root = Tk()
root.title("SoundPad")
root.geometry("500x120")

btn1 = Button(root, bg="white", command=first)
btn1.pack(side=LEFT, fill=BOTH, expand=True)

btn2 = Button(root, bg="white", command=second)
btn2.pack(side=LEFT, fill=BOTH, expand=True)

btn3 = Button(root, bg="white", command=third)
btn3.pack(side=LEFT, fill=BOTH, expand=True)

btn4 = Button(root, bg="white", command=fourth)
btn4.pack(side=LEFT, fill=BOTH, expand=True)

root.mainloop()

# from tkinter import *
# from tkinter import ttk
# import pygame.mixer
#
# pygame.mixer.init()
#
# controls = [0,0,0,0]
# sound1 = pygame.mixer.Sound("sample-3s.mp3")
# sound2 = pygame.mixer.Sound("sample-9s.mp3")
# sound3 = pygame.mixer.Sound("sample-12s.mp3")
# sound4 = pygame.mixer.Sound("sample-15s.mp3")
#
# def first():
#     global controls
#     if controls[0] == 0:
#         sound1.play(loops=-1)
#         controls[0] = 1
#         btn1.configure(bg='red')
#
#     elif controls[0] == 1:
#         sound1.stop()
#         controls[0] = 0
#         btn1.configure(bg='white')
#
# def second():
#     global controls
#     if controls[1] == 0:
#         sound2.play(loops=-1)
#         controls[1] = 1
#         btn2.configure(bg='green')
#
#     elif controls[1] == 1:
#         sound2.stop()
#         controls[1] = 0
#         btn2.configure(bg='white')
#
# def third():
#     global controls
#     if controls[2] == 0:
#         sound3.play(loops=-1)
#         controls[2] = 1
#         btn3.configure(bg='blue')
#
#     elif controls[2] == 1:
#         sound3.stop()
#         controls[2] = 0
#         btn3.configure(bg='white')
#
# def fourth():
#     global controls
#     if controls[3] == 0:
#         sound4.play(loops=-1)
#         controls[3] = 1
#         btn4.configure(bg='purple')
#
#     elif controls[3] == 1:
#         sound4.stop()
#         controls[3] = 0
#         btn4.configure(bg='white')
#
# root = Tk()
# root.title("SoundPad")
# root.geometry("500x120")
#
# btn1 = Button(root, bg="white", command=first)
# btn1.pack(side=LEFT, fill=BOTH, expand=True)
#
# btn2 = Button(root, bg="white", command=second)
# btn2.pack(side=LEFT, fill=BOTH, expand=True)
#
# btn3 = Button(root, bg="white", command=third)
# btn3.pack(side=LEFT, fill=BOTH, expand=True)
#
# btn4 = Button(root, bg="white", command=fourth)
# btn4.pack(side=LEFT, fill=BOTH, expand=True)
#
# root.mainloop()