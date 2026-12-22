def analyze_chunks(chunks):
    """Analyze chunks without storing all of them."""

    total_words = 0
    total_chunks = 0

    for chunk in chunks:
        word_count = len(chunk.split())

        total_words += word_count
        total_chunks += 1

    average_words = total_words / total_chunks if total_chunks > 0 else 0

    return {
        "total_words": total_words,
        "total_chunks": total_chunks,
        "average_words_per_chunk": round(average_words, 2),
    }
