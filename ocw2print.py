from utils.arg_parser import get_parser
from utils.download_files import download_sequential_files
from utils.pdf_processor import process_pdfs

if __name__ == "__main__":
    args = get_parser().parse_args()

    # Download PDFs from a base URL and merge them
    if args.base_url and args.range:
        download_sequential_files(
            base_url=args.base_url,
            start_range=args.range[0],
            end_range=args.range[1],
            output_dir=args.output_dir,
            file_extension=args.file_extension,
            zero_pad=args.zero_pad,
        )

        # Process the pdfs
        process_pdfs(args.output_dir, args.output_name)

    else:
        # Merge existing PDFs from a local directory
        process_pdfs(args.input_dir, args.output_name)
