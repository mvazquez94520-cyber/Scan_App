import sys
import os

# Ajouter le dossier courant au path pour résoudre les imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import tkinter as tk
from gui import PDFScannerApp

if __name__ == "__main__":
    root = tk.Tk()
    app = PDFScannerApp(root)
    root.mainloop()
