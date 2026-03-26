import tkinter as tk
from functions import *
import pygame as pg

class Menu():
        def __init__(self,Window):
                self.Window = Window
                pass
        
        def start(self,int):
            pg.mixer.init()            
            fun = functions()
            pg.mixer_music.load("sun.wav")
            pg.mixer_music.play()
            Mountain = tk.PhotoImage(file='mountain.png')
            Wallpaper = tk.Label(self.Window,
                                  image=Mountain)
            
            test = tk.PhotoImage(file='start(1).png')
            Forwards = tk.Button(self.Window, 
                                command= lambda: [functions().Selfdestruct(Forwards),
                                                fun.fade(),
                                                fun.ChangeBackground('#3f2a14',self.Window),
                                                fun.Selfdestruct(Wallpaper)],
                                image= test)

            test.image = test 
            Mountain.image = Mountain
            Wallpaper.pack()
            Forwards.pack()
    