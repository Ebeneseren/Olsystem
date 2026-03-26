import pygame as pg
import tkinter as tk
class functions():
    def __init__(self):
        pass
    def Selfdestruct(self, test):
        test.destroy()
    def fade(self):
        pg.mixer_music.fadeout(5000)
    def ChangeBackground(self, ColorHex, Window):
        Window.configure(background = ColorHex)