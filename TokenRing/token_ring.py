import threading
import time

class TokenRing:
    def __init__(self, numProcesses):
        self.num_processes = numProcesses
        self.threads = []
        self.mutex = threading.Semaphore(1)
        self.tokens = [threading.Event() for _ in range(numProcesses)]
        self.current_token = 0

        # Create a thread for each process
        for i in range(numProcesses):
            t = threading.Thread(target=self.process, args=(i,))
            self.threads.append(t)

    def start(self):
        for thread in self.threads:
            thread.start()

    def process(self, process_id):
        while True:
            # Wait until this process receives the token
            self.tokens[process_id].wait()

            # Acquire mutex and enter critical section
            self.mutex.acquire()
            print(f"Process {process_id} --> Received token, entering Critical Section.")
            time.sleep(2)  # Simulating work inside critical section
            print(f"Process {process_id} --> Leaving Critical Section, passing token.")
            self.mutex.release()

            # Pass token to next process in the ring
            next_process_id = (process_id + 1) % self.num_processes
            print(f"Process {process_id} --> Passing token to Process {next_process_id}\n")
            self.tokens[next_process_id].set()

            # Clear own token (release it)
            self.tokens[process_id].clear()

    def initiate_token_ring(self):
        print("=== Token Ring Mutual Exclusion ===")
        print(f"Total Processes: {self.num_processes}")
        print("Token starts at Process 0\n")
        # Give token to first process to start the ring
        self.tokens[0].set()

if __name__ == "__main__":
    num_processes = 4
    tokenRing = TokenRing(num_processes)
    tokenRing.start()
    tokenRing.initiate_token_ring()
