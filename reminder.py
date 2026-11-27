import pygame
from tkinter import *
from tkinter import messagebox as mb, simpledialog as sd
import datetime
import time

window = Tk()
window.title('Напоминание')
label = Label(text='Установите напоминание')
label.pack(pady=10)
set_button=Button(text='Установите напоминание', command=set)
set_button.pack(pady=10)

window.mainloop()