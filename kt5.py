from asyncore import read
from cProfile import label
from cgitb import text
import imaplib
import tkinter
from tkinter import N, ttk
from random import randint as rnd
from tkinter import font
from turtle import color


f = open('zadachi.txt', 'r', encoding='utf-8')
zadachi = []
for line in f:
    zadachi.append(line)

root = tkinter.Tk()
root.title('Окно')
root.geometry('1920x1080')
root.configure(bg='Black')
root.resizable(False, False)

title = ttk.Label(text='МОИ ТЕКУЩИЕ ЗАДАЧИ',font=('Impact', 40),foreground='yellow',underline=-1,background='black')
title.place(anchor='center', x=960,y=20)

spisok = ttk.Label(text='Прошло 741 дней от ' + zadachi[0] + '\n' +
'Прошло 740 дней от ' + zadachi[1] + '\n' +
'Прошло 479 дней от ' + zadachi[2] + '\n' +
'Прошло 150 дней от ' + zadachi[3] + '\n',background='black',font=('Arial', 20),foreground='red',justify='left')
spisok.place(anchor='center', x=1040,y=240)

spisok2 = ttk.Label(text='Прямо щас происходит ' + zadachi[4],background='black',font=('Arial', 20),foreground='orange',justify='left')
spisok2.place(anchor='center', x=965,y=360)

spisok3 = ttk.Label(text='Осталость 139 дней до ' + zadachi[5] + '\n' +
'Осталость 170 дней до ' + zadachi[6] + '\n' +
'Осталость 200 дней до ' + zadachi[7] + '\n' +
'Осталость 211 дней до ' + zadachi[8] + '\n' +
'Осталость 328 дней до ' + zadachi[9] + '\n',background='black',font=('Arial', 20),foreground='green',justify='left')
spisok3.place(anchor='center', x=1035,y=520)


root.mainloop()