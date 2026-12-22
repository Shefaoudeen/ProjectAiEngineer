def clean_text(lines):
    """Clean incoming lines incrementally."""

    for line in lines:
        cleaned_line = line.strip().lower()

        if cleaned_line:
            yield cleaned_line
