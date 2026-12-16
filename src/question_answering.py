
def answer_question(question, retrieved_context):

    if not retrieved_context:
        return "The supplied documents do not contain enough information to answer this question."

    answer_parts = []

    for item in retrieved_context:

        text = item.get("text", "").strip()

        if text:
            source = item.get("filename", "Unknown")
            page = item.get("page_number", "Unknown")

            answer_parts.append(
                f"{text}\nSource: {source}, Page: {page}"
            )

    if not answer_parts:
        return "The supplied documents do not contain enough information to answer this question."

    return "\n\n".join(answer_parts)
