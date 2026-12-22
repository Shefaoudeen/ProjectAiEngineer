def read_file(file_path):
    """Read a text file incrementally, one line at a time."""
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            yield line
