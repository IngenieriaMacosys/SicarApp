import tkinter as tk
from src.views.ventas_calculo.ventas_window import VentasWindow

def main():
    root = tk.Tk()
    app = VentasWindow(root)
    root.mainloop()

if __name__ == "__main__":
    main()