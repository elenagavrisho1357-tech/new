import pygame
from tkinter import *
from tkinter import messagebox as mb, simpledialog as sd
import datetime
import time


def set():
    rem = sd.askstring('Время напоминания', 'Введите время напоминания в формате ЧЧ:ММ (в 24-часовом формате)')
    if rem:
        try:
            hour = int(rem. split(':')[0])
            minute = int(rem.split(':')[1])
            now = datetime.datetime.now()
            print(now)
            dt = now.replace(hours=hour, minutes=minute)
            print(dt)
            t = dt.timestamp()
            print(t)
        except Exception as e:
            mb.showerror('Ошибка!', f'Произошла ошибка {e}')


window = Tk()
window.title('Напоминание')
label = Label(text='Установите напоминание')
label.pack(pady=10)
set_button=Button(text='Установите напоминание', command=set)
set_button.pack(pady=10)

window.mainloop()