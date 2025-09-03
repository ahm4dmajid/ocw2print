import subprocess


def download_sequential_files(
    base_url,
    end_range,
    start_range=1,
    output_dir=".",
    file_extension="pdf",
    zero_pad=None,
):
    if zero_pad is None:
        zero_pad = len(str(end_range))

    for i in range(start_range, end_range + 1):
        link = f"{base_url}{i:0{zero_pad}}.{file_extension}"
        try:
            subprocess.run(["wget", "-P", str(output_dir), link], check=True)
        except:
            print(f"Error downloading file {i}.")
