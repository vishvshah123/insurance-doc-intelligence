import pdfplumber

def extract_text_from_pdf(pdf_path_or_file):
    """
    Extracts text from a given PDF file path or file-like object.
    
    Args:
        pdf_path_or_file: String path to the PDF or a file-like object.
        
    Returns:
        String containing the full extracted text.
    """
    text = ""
    try:
        with pdfplumber.open(pdf_path_or_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"Error extracting text: {e}")
    return text
