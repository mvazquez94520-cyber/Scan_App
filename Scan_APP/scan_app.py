import tkinter as tk
from tkinter import filedialog, messagebox
import pdfplumber  # Remplace PyPDF2 pour une extraction plus robuste

class PDFScannerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Scanner PDF Simple")
        self.root.geometry("600x400")

        self.pdf = None
        self.pdf_file_path = None  # On conserve le chemin du PDF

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

        try:
            self.pdf_file_path = file_path
            with pdfplumber.open(file_path) as pdf:
                self.pdf = pdf
                num_pages = len(pdf.pages)
                self.pages_label.config(text=f"Nombre de pages : {num_pages}")

                if num_pages > 0:
                    first_page_text = pdf.pages[0].extract_text()
                    if not first_page_text:
                        first_page_text = "[Aucun texte détecté sur cette page. Le PDF est peut-être un scan d'images.]"
                    self.text_area.delete(1.0, tk.END)
                    self.text_area.insert(tk.END, first_page_text)
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible de charger le PDF.\n{e}")

if __name__ == "__main__":
    print("Script lancé, fenêtre Tkinter devrait apparaître...")
    root = tk.Tk()
    app = PDFScannerApp(root)
    root.mainloop()
