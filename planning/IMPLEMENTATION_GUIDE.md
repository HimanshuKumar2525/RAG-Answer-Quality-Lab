# Implementation guide

Follow this sequence. Write and understand each module yourself.

## Milestone 1 — Documents
- Gather at least 20 public documents.
- Check that each source can legally be used and redistributed.
- Fill in `documents/source_register.csv`.
- Implement `load_documents()` and verify extracted text and page metadata.

## Milestone 2 — Chunking
- Choose and document a chunk size and overlap.
- Implement `create_chunks()`.
- Inspect several chunks manually for readability and source metadata.

## Milestone 3 — Embeddings and index
- Choose an embedding model suitable for your computer.
- Implement embedding generation.
- Build a FAISS index.
- Record model name, version and similarity settings.

## Milestone 4 — Retrieval
- Implement top-k retrieval.
- Test with questions whose answers are known from your documents.
- Confirm the returned passages are relevant and preserve source IDs.

## Milestone 5 — Answer generation
- Choose a generation method permitted by your track.
- Pass only retrieved context to the answer-generation step.
- Require source references and an explicit insufficient-evidence response.

## Milestone 6 — Evaluation
- Prepare a fixed test set (for example, 20 questions).
- Define hit@k: a question is a hit if at least one expected source/evidence item is retrieved in the top-k.
- Define a faithfulness rubric. Example: Supported / Partially supported / Unsupported.
- Evaluate consistently; record human review if used.
- Save raw results before calculating aggregate metrics.

## Milestone 7 — Failure analysis
Discuss actual observed failures, such as:
- relevant passage not retrieved
- chunk too small or too large
- PDF extraction damaged tables or reading order
- answer added claims not present in context
- document set did not contain the answer

Do not claim a failure occurred unless your experiments show it.
