def chunk_documents(documents, chunk_size=500, overlap=50):
    
    chunks = []

    for document in documents:

        text = document["text"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end]

            chunks.append({
                "filename": document["filename"],
                "page_number": document["page_number"],
                "text": chunk_text
            })

            start += chunk_size - overlap

    return chunks

if __name__ == "__main__":
    
    from document_processing import load_documents

    documents = load_documents()

    chunks = chunk_documents(documents)

    print("Total documents pages:", len(documents))
    print("Total chunks created:", len(chunks))

    if chunks:
        print("\nFirst chunk:")
        print(chunks[0]["text"])