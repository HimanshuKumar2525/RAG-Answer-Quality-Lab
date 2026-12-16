from pathlib import Path
from pypdf import PdfReader

def load_documents():

    documents = []

    folder_path = Path(__file__).resolve().parent.parent / "documents"

    pdf_files = list(folder_path.glob("*.pdf"))

    print("Total PDF files found:", len(pdf_files))

    for pdf_file in pdf_files:

        reader = PdfReader(pdf_file)

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text()

            if text:
                documents.append({
                    "filename": pdf_file.name,
                    "page_number": page_number,
                    "text": text
                })

    return documents


if __name__ == "__main__":

    docs = load_documents()

    print("Total pages loaded:", len(docs))

    if docs:
        print("\nFirst page text:")
        print(docs[0]["text"][:500])