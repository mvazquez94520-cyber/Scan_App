import tkinter as tk
from tkinter import filedialog, messagebox
from pdf_utils import load_pdf, get_number_of_pages, extract_text_from_page

class PDFScannerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Scanner PDF Simple")
        self.root.geometry("600x400")

        self.pdf = None

        # Bouton pour charger un PDF
        self.load_button = tk.Button(root, text="Charger un PDF", command=self.load_pdf_file)
        self.load_button.pack(pady=10)

        # Label pour afficher le nombre de pages
        self.pages_label = tk.Label(root, text="")
        self.pages_label.pack(pady=10)

        # Zone de texte pour afficher le contenu
        self.text_area = tk.Text(root, wrap=tk.WORD)
        self.text_area.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

    def load_pdf_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
        if not file_path:
            return

        self.pdf = load_pdf(file_path)
        if not self.pdf:
            messagebox.showerror("Erreur", "Impossible de charger le PDF.")
            return

        num_pages = get_number_of_pages(self.pdf)
        self.pages_label.config(text=f"Nombre de pages : {num_pages}")

        # Affiche le texte de la première page
        first_page_text = extract_text_from_page(self.pdf, 0)
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, first_page_text)
