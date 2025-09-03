import argparse


def parse_range(s):
    try:
        if ":" not in s:
            raise ValueError("Range must be in form start:end or :end")
        start_str, end_str = s.split(":")
        start = int(start_str) if start_str else 1
        end = int(end_str) if end_str else 1

        return (start, end)
    except Exception:
        raise argparse.ArgumentTypeError(f"Invalid range format: {s}")


def get_parser():
    parser = argparse.ArgumentParser()

    parser.add_argument("--base_url", help="url prefix")
    parser.add_argument(
        "--range",
        type=parse_range,
        help="Range in the form start:end, e.g. 2:23 or :23",
    )
    parser.add_argument("--zero_pad", type=int)
    parser.add_argument("--file_extension", default="pdf")
    parser.add_argument("-i", "--input_dir", default=".")
    parser.add_argument("-o", "--output_dir", default=".")
    parser.add_argument("--output_name", default="merged_output.pdf")

    return parser
