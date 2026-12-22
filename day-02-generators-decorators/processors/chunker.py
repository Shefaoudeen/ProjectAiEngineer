def chunk_text(lines, chunk_size=100):
    """Generate chunks containing a maximum number of words."""

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    buffer = []

    for line in lines:
        words = line.split()

        for word in words:
            buffer.append(word)

            if len(buffer) == chunk_size:
                yield " ".join(buffer)
                buffer = []

    # Produce the remaining words
    if buffer:
        yield " ".join(buffer)
