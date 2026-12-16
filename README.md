# RAG Answer Quality Lab

## Project Overview
This project is a Python-based Retrieval-Augmented Generation (RAG) system that searches PDF documents and retrieves relevant information to answer user questions.

## Technologies Used
- Python 3.11
- PyPDF
- Sentence Transformers
- FAISS
- Pandas
- NumPy

## Project Features
- PDF document loading and text extraction
- Text chunking with overlap
- Text embeddings generation
- Vector storage and similarity search using FAISS
- Question answering using retrieved document context
- Basic retrieval evaluation
- Evaluation results saved in CSV format

## Project Structure

```text
RAG_Answer_Quality_Lab/
├── documents/
├── src/
│   ├── document_processing.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── retrieval.py
│   ├── question_answering.py
│   ├── evaluation.py
│   ├── main.py
│   └── run_evaluation.py
├── evaluation/
│   └── test_questions.csv
├── results/
│   ├── evaluation_results.csv
│   └── failure_analysis.md
├── requirements.txt
└── README.md
```

## Installation

1. Install Python 3.11.
2. Open the project folder in VS Code.
3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate it on Windows:

```powershell
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

Start the RAG application:

```bash
python src/main.py
```

Run evaluation:

```bash
python src/run_evaluation.py
```

## Evaluation

The evaluation script checks whether the expected source document appears in the retrieved results.

Results are saved in:

`results/evaluation_results.csv`

Note: Retrieval hit rate based on filename matching does not measure answer correctness or faithfulness.

## Limitations
- Answers currently display retrieved text chunks.
- PDF extraction may produce incomplete text.
- Retrieval quality depends on document content and chunking.
- More detailed answer-quality evaluation is needed.

## Future Improvements
- Improve answer generation.
- Add semantic relevance evaluation.
- Improve source citations.
- Expand and diversify evaluation questions.

## Author
Himanshu Kumar