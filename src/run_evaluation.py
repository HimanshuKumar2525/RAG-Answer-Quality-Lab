
import pandas as pd
from pathlib import Path

from document_processing import load_documents
from chunking import chunk_documents
from embeddings import create_embeddings
from retrieval import create_vector_store, search_documents
from question_answering import answer_question
from evaluation import evaluate_retrieval


def main():

    print("Starting RAG Evaluation...")

    base_path = Path(__file__).resolve().parent.parent

    questions_file = base_path / "evaluation" / "test_questions.csv"

    results_folder = base_path / "results"
    results_folder.mkdir(exist_ok=True)

    test_data = pd.read_csv(questions_file)

    documents = load_documents()
    chunks = chunk_documents(documents)

    if not chunks:
        print("No document chunks found.")
        return

    texts = [chunk["text"] for chunk in chunks]

    embeddings = create_embeddings(texts)

    index = create_vector_store(embeddings)

    results = []
    retrieved_results = []

    for _, row in test_data.iterrows():

        question = row["question"]

        query_embedding = create_embeddings([question])

        retrieved = search_documents(
            query_embedding, index, chunks, top_k=3
        )

        answer = answer_question(question, retrieved)

        retrieved_results.append(retrieved)

        results.append({
            "question_id": row["question_id"],
            "question": question,
            "answer": answer,
            "expected_source_file": row["expected_source_file"],
            "retrieved_sources": ", ".join(
                item["filename"] for item in retrieved
            )
        })

    hit_rate = evaluate_retrieval(
        test_data.to_dict("records"),
        retrieved_results
    )

    output_file = results_folder / "evaluation_results.csv"

    pd.DataFrame(results).to_csv(output_file, index=False)

    print("\nEvaluation Completed!")
    print("Retrieval Hit Rate:", round(hit_rate * 100, 2), "%")
    print("Results saved at:", output_file)


if __name__ == "__main__":
    main()
