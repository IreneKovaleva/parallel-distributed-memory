import sys
import os
import argparse

sys.path.append(os.path.join(os.getcwd(), 'sockets'))
sys.path.append(os.path.join(os.getcwd(), 'files'))
sys.path.append(os.path.join(os.getcwd(), 'shared_memory'))

from sockets.main import run_sockets
from files.main import run_files
from shared_memory.main import run_shared_memory

def main():
    parser = argparse.ArgumentParser(description="Run IPC Benchmarks")
    parser.add_argument("--cycles", type=int, default=1000, help="Number of IPC cycles")
    parser.add_argument("--env", type=str, choices=["one", "two", "all"], default="all", help="Environment: one (Py-Py), two (Py-Java), or all")
    args = parser.parse_args()

    print(f"Starting IPC Benchmarks ({args.cycles} cycles each)...")
    
    results = []
    
    # Sockets
    if args.env in ["one", "all"]:
        os.chdir('sockets')
        t, a = run_sockets(args.cycles, env='one')
        results.append(("Sockets (One Env)", t, a * 1000))
        os.chdir('..')
    if args.env in ["two", "all"]:
        os.chdir('sockets')
        t, a = run_sockets(args.cycles, env='two')
        results.append(("Sockets (Two Env)", t, a * 1000))
        os.chdir('..')
    
    # Files
    if args.env in ["one", "all"]:
        os.chdir('files')
        t, a = run_files(args.cycles, env='one')
        results.append(("Files (One Env)", t, a * 1000))
        os.chdir('..')
    if args.env in ["two", "all"]:
        os.chdir('files')
        t, a = run_files(args.cycles, env='two')
        results.append(("Files (Two Env)", t, a * 1000))
        os.chdir('..')
    
    # Shared Memory
    if args.env in ["one", "all"]:
        os.chdir('shared_memory')
        t, a = run_shared_memory(args.cycles, env='one')
        results.append(("Shared Memory (One Env)", t, a * 1000))
        os.chdir('..')
    if args.env in ["two", "all"]:
        os.chdir('shared_memory')
        t, a = run_shared_memory(args.cycles, env='two')
        results.append(("Shared Memory (Two Env)", t, a * 1000))
        os.chdir('..')
    
    print("\n--- IPC Test Results ---")
    for method, total, avg in results:
        print(f"Method: {method}")
        print(f"  Total time: {total:.4f} s")
        print(f"  Avg latency: {avg:.4f} ms")
        print()

if __name__ == "__main__":
    main()
