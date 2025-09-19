import tkinter as tk
from tkinter import messagebox

class KBCGameGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Kaun Banega Karod Pati")
        self.root.geometry("600x400")
        
        self.name_label = tk.Label(self.root, text="Dear Contestant, please enter your name:")
        self.name_label.pack()
        
        self.name_entry = tk.Entry(self.root)
        self.name_entry.pack()
        
        self.start_button = tk.Button(self.root, text="Start Game", command=self.start_game)
        self.start_button.pack()
        
    def start_game(self):
        name = self.name_entry.get()
        messagebox.showinfo("Welcome", f"Welcome to Kaun Banega Karod Pati {name}!")
        
        def display_question(que):
            messagebox.showinfo("THE HEAVENS HAVE SENT YOU A QUESTION!", f"Q. {que}")
        
        display_question("UWU YAMETE!?")
        self.root.destroy()

game_gui = KBCGameGUI()
game_gui.root.mainloop()