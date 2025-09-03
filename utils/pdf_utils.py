import subprocess


def get_page_count(pdf_path):
    try:
        result = subprocess.run(
            ["pdftk", str(pdf_path), "dump_data"],
            capture_output=True,
            text=True,
            timeout=30,
        )

        if result.returncode != 0:
            print(f"Error getting page count for {pdf_path}: {result.stderr}")
            return None

        # Parse the output to find NumberOfPages
        for line in result.stdout.split("\n"):
            if line.startswith("NumberOfPages:"):
                return int(line.split(":")[1].strip())

        print(f"Could not find page count in pdftk output for {pdf_path}")
        return None

    except subprocess.TimeoutExpired:
        print(f"Timeout getting page count for {pdf_path}")
        return None
    except Exception as e:
        print(f"Error getting page count for {pdf_path}: {str(e)}")
        return None


def remove_last_page(input_path, output_path):
    try:
        page_count = get_page_count(input_path)
        if page_count is None:
            return False

        # Remove last page
        result = subprocess.run(
            ["pdftk", str(input_path), "cat", "1-r2", "output", str(output_path)],
            capture_output=True,
            text=True,
            timeout=60,
        )

        if result.returncode == 0:
            print(f"\tRemoved last page ({page_count} -> {page_count - 1} pages)")
            return True
        else:
            print(f"Error removing last page from {input_path}: {result.stderr}")
            return False

    except subprocess.TimeoutExpired:
        print(f"Timeout removing last page from {input_path}")
        return False
    except Exception as e:
        print(f"Error removing last page from {input_path}: {str(e)}")
        return False


def remove_odd_last_page(input_path, output_path):
    page_count = get_page_count(input_path)
    if page_count & 1:
        if remove_last_page(input_path, output_path):
            return True
        return False

    # For even #pages, copy the pdf as it is,
    result = subprocess.run(
        ["cp", str(input_path), str(output_path)],
        capture_output=True,
        text=True,
        timeout=60,
    )
    if result.returncode != 0:
        return False

    return True


def merge_pdfs(processed_files, output_path):
    try:
        cmd = (
            ["pdftk"]
            + [str(f) for f in processed_files]
            + ["cat", "output", str(output_path)]
        )
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)

        if result.returncode == 0:
            final_page_count = get_page_count(output_path)
            print(f"Successfully merged all files!")
            print(f"Total pages in final merged file: {final_page_count}")
            return True
        else:
            print(f"Error merging PDFs: {result.stderr}")
            return False

    except subprocess.TimeoutExpired:
        print("Timeout during PDF merge operation")
        return False
    except Exception as e:
        print(f"Error merging PDFs: {str(e)}")
        return False
