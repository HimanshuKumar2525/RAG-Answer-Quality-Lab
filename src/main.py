
from document_processing import load_documents
from chunking import chunk_documents
from embeddings import create_embeddings
from retrieval import create_vector_store, search_documents
from question_answering import answer_question


def main():

    print("Loading PDF documents...")

    documents = load_documents()

    if not documents:
        print("No PDF documents found in documents folder.")
        return

    print("Creating text chunks...")

    chunks = chunk_documents(documents)

    if not chunks:
        print("No text chunks were created.")
        return

    print("Generating embeddings...")

    texts = [chunk["text"] for chunk in chunks]

    embeddings = create_embeddings(texts)

    print("Creating FAISS vector store...")

    index = create_vector_store(embeddings)

    print("\nRAG System is Ready!")

    while True:

        question = input("\nEnter your question (type exit to stop): ")

        if question.lower() == "exit":
            break

        query_embedding = create_embeddings([question])

        results = search_documents(
            query_embedding,
            index,
            chunks,
            top_k=3
        )

        answer = answer_question(question, results)

        print("\nAnswer:")
        print(answer)


if __name__ == "__main__":
    main()
