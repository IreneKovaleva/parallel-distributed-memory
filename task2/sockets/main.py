import socket
import subprocess
import time
import random
import os

def run_sockets(cycles=1000, env='two'):
    port = 5001
    if env == 'one':
        java_process = subprocess.Popen(['python3', 'PythonHelper.py', str(port)])
    else:
        java_process = subprocess.Popen(['java', 'Helper.java', str(port)])
    
    time.sleep(2)

    latencies = []

    start_total = time.time()
    for _ in range(cycles):
        number = str(random.randint(1, 10000))
        
        start_cycle = time.time()
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect(('localhost', port))
            s.sendall((number + '\n').encode())
            response = s.recv(1024).decode().strip()
        end_cycle = time.time()
        
        latencies.append(end_cycle - start_cycle)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect(('localhost', port))
        s.sendall(b'STOP\n')

    java_process.wait()
    end_total = time.time()

    avg_latency = sum(latencies) / cycles
    total_time = end_total - start_total

    print(f"Sockets: Total={total_time:.4f}s, Avg={avg_latency*1000:.4f}ms")
    return total_time, avg_latency

if __name__ == "__main__":
    run_sockets()
