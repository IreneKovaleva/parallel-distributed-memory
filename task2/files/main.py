import subprocess
import time
import random
import os
from pathlib import Path

def run_files(cycles=1000, env='two'):
    req_file = Path("request.txt")
    res_file = Path("response.txt")
    req_ready = Path("request.ready")
    res_ready = Path("response.ready")

    for f in [req_file, res_file, req_ready, res_ready]:
        if f.exists(): f.unlink()

    if env == 'one':
        java_process = subprocess.Popen(['python3', 'PythonHelper.py'])
    else:
        java_process = subprocess.Popen(['java', 'Helper.java'])
    
    latencies = []

    start_total = time.time()
    for _ in range(cycles):
        number = str(random.randint(1, 10000))
        
        start_cycle = time.time()
        req_file.write_text(number)
        req_ready.touch()

        while not res_ready.exists():
            time.sleep(0.001)
        
        response = res_file.read_text().strip()
        res_ready.unlink()
        end_cycle = time.time()
        
        latencies.append(end_cycle - start_cycle)

    req_file.write_text("STOP")
    req_ready.touch()

    java_process.wait()
    end_total = time.time()

    avg_latency = sum(latencies) / cycles
    total_time = end_total - start_total

    print(f"Files: Total={total_time:.4f}s, Avg={avg_latency*1000:.4f}ms")
    return total_time, avg_latency

if __name__ == "__main__":
    run_files()
