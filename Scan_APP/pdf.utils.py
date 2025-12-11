from PyPDF2 import PdfReader

def load_pdf(file_path):
    """Charge le PDF et retourne l'objet PdfReader"""
    try:
        pdf = PdfReader(file_path)
        return pdf
    except Exception as e:
        print(f"Erreur lors du chargement du PDF: {e}")
        return None

def get_number_of_pages(pdf):
    """Retourne le nombre de pages du PDF"""
    if pdf:
        return len(pdf.pages)
    return 0

def extract_text_from_page(pdf, page_number):
    """Extrait le texte d'une page spécifique"""
    if pdf and 0 <= page_number < len(pdf.pages):
        page = pdf.pages[page_number]
        return page.extract_text()
    return ""
