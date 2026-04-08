import fitz  # PyMuPDF library for handling PDF files

def extract_text_from_pdf(file_path):
    """
    Extracts all text from a PDF file.

    Parameters:
        file_path (str): Path to the PDF file.

    Returns:
        str: Concatenated text from all pages in the PDF.
    """
    doc = fitz.open(file_path)  # Open the PDF document
    text = ""

    for page in doc:
        text += page.get_text()  # Extract text from each page

    return text

if __name__ == "__main__":
    pdf_path = "i-765_instructions.pdf"  # Path to the PDF file

    # Extract text from PDF
    extracted_text = extract_text_from_pdf(pdf_path)

    # Save the extracted text to a file
    with open("extracted.txt", "w", encoding="utf-8") as f:
        f.write(extracted_text)

    print("Text successfully extracted and saved to 'extracted.txt'")
