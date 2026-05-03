# Parallel Programming and IPC Laboratory

This project explores multithreading in Java and Inter-Process Communication (IPC) between Python and Java.

---

## Task 1: Java Multithreading (Race Condition & Deadlock)

We test how threads work with shared money in a bank system.

### Scenarios:
*   **Race Condition (BAD)**: No synchronization. Money is lost because threads overwrite each other.
*   **Race Condition (FIXED)**: Fixed with `synchronized`. Every transfer is safe.
*   **Deadlock (BAD)**: Threads lock each other and the system stops.
*   **Deadlock (FIXED)**: Fixed by locking accounts in a strict order (by ID).

### How it works:
*   We use a `Scenario` interface to test different methods.
*   We use `ExecutorService` to manage threads and detect if the program hangs (Deadlock).

---

## Task 2: IPC (Python + Java)

We compare three ways for Python and Java to talk to each other.

### IPC Methods:
1.  **Sockets**: Sending messages over the local network.
2.  **Shared Memory**: Fast data exchange through a shared memory file.
3.  **Files**: Slow exchange by writing and reading text files.

### Environments:
The project compares:
*   **One Environment**: Python talking to Python (fast).
*   **Two Environments**: Python talking to Java (has more overhead).

---

## Technology Choice

*   **Java**: Good for complex threads and bank logic.
*   **Python**: Good for automation, scripts, and managing IPC.

---

## How to Run

### Task 1 (Java):
```bash
# Compile
javac task1/*.java
# Run
java task1.Main
```

### Task 2 (IPC):
```bash
cd task2
# Run everything (compare all methods)
python3 main.py --env all
# Test only One Environment (Python-Python)
python3 main.py --env one
# Test only Two Environments (Python-Java)
python3 main.py --env two
```

---

## Conclusions
*   **Task 1**: You must use synchronization to keep data safe. Ordering locks prevents the system from hanging.
*   **Task 2**: Sockets are the most reliable for different languages. Shared Memory is fastest for the same language but harder to sync between Python and Java.
