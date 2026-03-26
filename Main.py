import tkinter as tk
from Menu import *

class Main(tk.Tk):
    def __init__(self):
        tk.Tk.__init__(self)
        #INTEGER
        self.integer = tk.IntVar()
        self.integer.set(0)
        
        #BUTTONS
        Menu(self).start(int = self.integer)
        #ENTRY
 
    




app = Main()
app.configure(background= "#00e6e6")
app.mainloop()