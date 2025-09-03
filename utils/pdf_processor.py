import tempfile
from pathlib import Path

from .pdf_utils import remove_odd_last_page, merge_pdfs


def process_pdfs(input_dir, output_filename="merged_output.pdf"):
    input_path = Path(input_dir)

    if not input_path.exists():
        print(f"Error: Directory '{input_dir}' does not exist.")
        return

    # Find all PDF files in the directory
    pdf_files = list(input_path.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDF files found in '{input_dir}'")
        return

    # Sort files
    pdf_files.sort()

    # Create temporary directory for processed files
    with tempfile.TemporaryDirectory() as temp_dir:
        processed_files = []
        temp_path = Path(temp_dir)

        # Process each pdf
        for pdf_file in pdf_files:
            # Remove last page for consistent printing
            temp_removed = temp_path / f"removed_{pdf_file.name}"
            if not remove_odd_last_page(pdf_file, temp_removed):
                print(f"Failed to process {pdf_file.name}, skipping...")
                continue

            processed_files.append(temp_removed)

        # Merge processed files
        if processed_files:
            output_path = input_path / output_filename
            if merge_pdfs(processed_files, output_path):
                print(f"\nAll done! Merged file saved as: {output_path}")
            else:
                print("\nFailed to create final merged file")
        else:
            print("\nNo files were successfully processed")
