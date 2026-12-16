
def evaluate_retrieval(test_cases, retrieved_results):

    if not test_cases:
        return 0.0

    hits = 0
    total = 0

    for test_case, results in zip(test_cases, retrieved_results):

        expected_source = test_case.get("expected_source_file", "")

        if not isinstance(expected_source, str) or not expected_source.strip():
            continue

        total += 1

        found = any(
            expected_source.strip().lower() in
            item.get("filename", "").lower()
            for item in results
        )

        if found:
            hits += 1

    if total == 0:
        return 0.0

    return hits / total


def evaluate_faithfulness(answers, retrieved_contexts):

    if not answers:
        return 0.0

    supported = 0
    total = 0

    for answer, contexts in zip(answers, retrieved_contexts):

        if not answer or not contexts:
            continue

        total += 1

        context_text = " ".join(
            item.get("text", "").lower()
            for item in contexts
        )

        if answer.lower() in context_text:
            supported += 1

    return supported / total if total else 0.0
