import time
import os
import mmap

def main():
    file_path = "shared.dat"
    log_file = "ipc_log.txt"

    with open(file_path, "r+b") as f:
        mm = mmap.mmap(f.fileno(), 1024)

        while True:
            status = mm[0]

            if status == 1: # Processing requested
                number = int.from_bytes(mm[1:5], byteorder='big')
                
                with open(log_file, "a") as f_log:
                    f_log.write(f"ShMemPythonHelper: {number}\n")

                mm[0] = 2 # Done
            elif status == 3: # Stop
                break

            time.sleep(0.0001)
        
        mm.close()

if __name__ == "__main__":
    main()
