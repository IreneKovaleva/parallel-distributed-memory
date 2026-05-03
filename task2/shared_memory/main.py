import subprocess
import time
import random
import os
import mmap

def run_shared_memory(cycles=1000, env='two'):
    file_path = "shared.dat"
    with open(file_path, "wb") as f:
        f.write(b'\x00' * 1024)

    if env == 'one':
        java_process = subprocess.Popen(['python3', 'PythonHelper.py'])
    else:
        java_process = subprocess.Popen(['java', 'Helper.java'])
    
    latencies = []

    with open(file_path, "r+b") as f:
        mm = mmap.mmap(f.fileno(), 1024)

        start_total = time.time()
        for _ in range(cycles):
            number = random.randint(1, 10000)
            
            start_cycle = time.time()
            
            mm.seek(1)
            mm.write(number.to_bytes(4, byteorder='big'))
            mm[0] = 1 # Java processing
            
            while mm[0] != 2:
                time.sleep(0.0001)
            
            mm[0] = 0 # Python writing
            end_cycle = time.time()
            
            latencies.append(end_cycle - start_cycle)

        mm[0] = 3 # Stop
        mm.close()

    java_process.wait()
    end_total = time.time()

    avg_latency = sum(latencies) / cycles
    total_time = end_total - start_total

    print(f"SharedMem: Total={total_time:.4f}s, Avg={avg_latency*1000:.4f}ms")
    return total_time, avg_latency

if __name__ == "__main__":
    run_shared_memory()
