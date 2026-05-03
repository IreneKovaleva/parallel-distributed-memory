import sys
import os

sys.path.append(os.path.join(os.getcwd(), 'sockets'))
sys.path.append(os.path.join(os.getcwd(), 'files'))
sys.path.append(os.path.join(os.getcwd(), 'shared_memory'))

from sockets.main import run_sockets
from files.main import run_files
from shared_memory.main import run_shared_memory

def main():
    print("Starting IPC Benchmarks (1000 cycles each)...")
    
    results = []
    
    # Sockets
    os.chdir('sockets')
    t_sock, a_sock = run_sockets()
    results.append(("Sockets", t_sock, a_sock * 1000))
    os.chdir('..')
    
    # Files
    os.chdir('files')
    t_file, a_file = run_files()
    results.append(("Files", t_file, a_file * 1000))
    os.chdir('..')
    
    # Shared Memory
    os.chdir('shared_memory')
    t_shmem, a_shmem = run_shared_memory()
    results.append(("Shared Memory", t_shmem, a_shmem * 1000))
    os.chdir('..')
    
    print("\nIPC COMPARISON TABLE")
    print(f"{'Method':<20} | {'Total Time (s)':<15} | {'Avg Latency (ms)':<15}")
    print("-" * 55)
    for method, total, avg in results:
        print(f"{method:<20} | {total:<15.4f} | {avg:<15.4f}")

if __name__ == "__main__":
    main()
