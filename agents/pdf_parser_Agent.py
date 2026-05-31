from pypdf import PdfReader
import os

def extract_profile_text(file_path="./Profile.pdf"):
    """
    Extracts all text from a PDF file.
    
    Args:
        file_path: Path to the PDF file (default: ./Profile.pdf)
    
    Returns:
        str: Combined text from all pages
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"PDF file not found at: {file_path}")
    
    reader = PdfReader(file_path)
    number_of_pages = len(reader.pages)
    
    print(f"Extracting text from {number_of_pages} pages...\n")
    
    # Extract text from all pages
    all_text = "\n\n".join(page.extract_text() for page in reader.pages)
    
    return all_text
