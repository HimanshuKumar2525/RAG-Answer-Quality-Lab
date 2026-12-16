
from sentence_transformers import SentenceTransformer

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(texts):

    embeddings = model.encode(texts)

    return embeddings


if __name__ == "__main__":

    sample_texts = [
        "Artificial Intelligence is useful.",
        "Machine Learning helps computers learn."
    ]

    vectors = create_embeddings(sample_texts)

    print("Embeddings created successfully!")
    print("Number of vectors:", len(vectors))
    print("Vector dimensions:", vectors.shape)
