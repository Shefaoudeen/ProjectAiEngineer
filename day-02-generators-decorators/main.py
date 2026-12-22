import logging
from pathlib import Path

from processors.reader import read_file
from processors.cleaner import clean_text
from processors.chunker import chunk_text
from processors.analyzer import analyze_chunks

from decorators.timing import measure_time
from decorators.logging import log_execution

BASE_DIR = Path(__file__).resolve().parent

DOCUMENT_FOLDER = BASE_DIR / "sample_documents"

document_files = sorted(DOCUMENT_FOLDER.glob("*.txt"))
CHUNK_SIZE = 100


@log_execution
@measure_time
def process_documents():

    total_documents = 0
    total_chunks = 0
    total_words = 0

    document_files = sorted(DOCUMENT_FOLDER.glob("*.txt"))
    print(f"Found {len(document_files)} document(s) to process.\n")
    print("\nStarting document processing...\n")

    for file_path in document_files:

        print(f"Processing: {file_path.name}")

        try:
            # Step 1: Read file
            lines = read_file(file_path)

            # Step 2: Clean text
            cleaned_lines = clean_text(lines)

            # Step 3: Generate chunks
            chunks = chunk_text(cleaned_lines, chunk_size=CHUNK_SIZE)

            # Step 4: Analyze chunks
            results = analyze_chunks(chunks)

            print(f"Chunks generated: {results['total_chunks']}")

            print(f"Words processed: {results['total_words']}\n")

            total_documents += 1
            total_chunks += results["total_chunks"]
            total_words += results["total_words"]

        except FileNotFoundError:
            logging.exception("File not found: %s", file_path)
            print(f"Skipping missing file: {file_path}\n")
            continue

        except Exception:
            logging.exception("Failed to process: %s", file_path)
            print(f"Skipping failed file: {file_path}\n")
            continue

    average_words = total_words / total_chunks if total_chunks > 0 else 0

    print("--------------------------------")
    print(f"Total documents: {total_documents}")
    print(f"Total chunks: {total_chunks}")
    print(f"Total words: {total_words}")
    print(f"Average words per chunk: {average_words:.2f}")
    print("--------------------------------")

    print("\nProcessing completed.")


# Create logs directory if it doesn't exist
Path("logs").mkdir(parents=True, exist_ok=True)

if __name__ == "__main__":

    logging.basicConfig(
        filename="logs/processing.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )

    process_documents()
