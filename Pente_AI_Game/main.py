import tkinter as tk
from pente_gui import PenteGUI
from tkinter import messagebox
from pente_board import PenteBoard
from pente_ai import PenteAI

if __name__ == "__main__":
    root = tk.Tk()
    app = PenteGUI(root)
    root.mainloop()
