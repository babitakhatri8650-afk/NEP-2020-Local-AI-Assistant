
from pathlib import Path
from pypdf import PdfReader

# Find the main project directory
ROOT = Path(__file__).resolve().parents[1]

# Define the PDF file location
PDF_PATH = ROOT / "data" / "documents" / "NEP_2020.pdf"


# Step 1: Extract text from every PDF page
def extract_text_from_pdf(pdf_path):

    reader = PdfReader(str(pdf_path))
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""
        text = text.strip()

        if text:
            pages.append({
                "page_number": page_number,
                "text": text
            })

    return pages


# Step 2: Divide extracted text into smaller chunks
def create_chunks(pages, chunk_size=1000, overlap=150):

    chunks = []

    for page in pages:

        text = page["text"]
        page_number = page["page_number"]

        start = 0

        while start < len(text):

            end = min(start + chunk_size, len(text))

            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "page_number": page_number
                })

            if end == len(text):
                break

            start = end - overlap

    return chunks


# Step 3: Run the document processing pipeline
if __name__ == "__main__":

    print("Loading NEP 2020 PDF...")

    pages = extract_text_from_pdf(PDF_PATH)

    print("Total extracted pages:", len(pages))

    chunks = create_chunks(pages)

    print("Total generated chunks:", len(chunks))

    print("\nFirst chunk:")
    print(chunks[0]["text"][:500] if chunks else "No text found.")

    if chunks:
        print("\nSource PDF page:", chunks[0]["page_number"])
