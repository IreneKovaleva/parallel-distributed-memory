import time
import os
from pathlib import Path

def main():
    req_file = Path("request.txt")
    res_file = Path("response.txt")
    req_ready = Path("request.ready")
    res_ready = Path("response.ready")
    log_file = "ipc_log.txt"

    while True:
        while not req_ready.exists():
            time.sleep(0.001)

        input_data = req_file.read_text().strip()
        req_ready.unlink()

        if input_data == "STOP":
            break

        with open(log_file, "a") as f:
            f.write(f"FilePythonHelper: {input_data}\n")

        res_file.write_text(input_data)
        res_ready.touch()

if __name__ == "__main__":
    main()
