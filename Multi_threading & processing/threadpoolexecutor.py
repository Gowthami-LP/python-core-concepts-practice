
from concurrent.futures import ThreadPoolExecutor
import time

def download_file(file_name):
    print(f"Downloading {file_name}")

    time.sleep(2)

    return f"{file_name} downloaded successfully"


if __name__ == "__main__":

    files = ["file1.pdf", "file2.pdf", "file3.pdf"]

    with ThreadPoolExecutor(max_workers=3) as executor:

        results = executor.map(download_file, files)

        for result in results:
            print(result)
