# RAG Answer Quality Lab – Failure Analysis

## 1. Project Overview
This project uses Python to build a Retrieval-Augmented Generation (RAG) system that searches PDF documents and retrieves relevant information.

## 2. Observed Issues

- Some retrieved text contains incomplete sentences.
- PDF extraction may produce formatting issues.
- Similar documents can return irrelevant chunks.
- Retrieved text is displayed instead of a properly summarized answer.
- Filename matching alone does not confirm answer accuracy.

## 3. Possible Reasons

- Incorrect expected source filenames.
- Poor document chunking.
- Irrelevant or incomplete retrieved context.
- Limited evaluation questions.

## 4. Improvements

- Correct expected source filenames.
- Improve chunk size and overlap.
- Increase and diversify test questions.
- Check whether answers are supported by retrieved evidence.
- Improve answer generation and source citations.

## 5. Conclusion

The project successfully loads PDF documents, creates embeddings, searches using FAISS, and evaluates retrieval performance. Further improvements are needed to increase answer relevance and reliability.