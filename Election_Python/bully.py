class BullyAlgorithm:
    def __init__(self, total):
        self.total = total
        self.coordinator = total      # highest ID is coordinator
        self.processes = [True] * total

        print("Creating processes...")
        for i in range(total):
            print(f"  P{i+1} created")
        print(f"P{self.coordinator} is the coordinator\n")

    def display(self):
        for i in range(self.total):
            status = "up" if self.processes[i] else "down"
            print(f"  P{i+1} is {status}")
        print(f"  Coordinator: P{self.coordinator}")

    def up_process(self, pid):
        if not self.processes[pid-1]:
            self.processes[pid-1] = True
            print(f"P{pid} is now up.")
        else:
            print(f"P{pid} is already up.")

    def down_process(self, pid):
        if self.processes[pid-1]:
            self.processes[pid-1] = False
            print(f"P{pid} is now down.")
        else:
            print(f"P{pid} is already down.")

    def run_election(self, pid):
        print(f"\nP{pid} initiates election...")
        self.coordinator = pid
        higher_found = False

        for i in range(pid, self.total):
            print(f"  Election message: P{pid} --> P{i+1}")
            if self.processes[i]:
                print(f"  P{i+1} responds OK (higher priority)")
                higher_found = True
                self.run_election(i + 1)
                return

        if not higher_found:
            self.coordinator = pid
            print(f"\n✅ P{pid} wins election! P{pid} is the new coordinator.")


def main():
    bully = None
    while True:
        print("\n=== Bully Algorithm ===")
        print("1. Create processes")
        print("2. Display processes")
        print("3. Bring process UP")
        print("4. Bring process DOWN")
        print("5. Run election")
        print("6. Exit")
        choice = int(input("Enter choice: "))

        if choice == 1:
            n = int(input("Enter number of processes: "))
            bully = BullyAlgorithm(n)
        elif choice == 2:
            bully.display()
        elif choice == 3:
            pid = int(input("Enter process ID to bring up: "))
            bully.up_process(pid)
        elif choice == 4:
            pid = int(input("Enter process ID to bring down: "))
            bully.down_process(pid)
        elif choice == 5:
            pid = int(input("Enter process ID to initiate election: "))
            bully.run_election(pid)
            bully.display()
        elif choice == 6:
            print("Exiting...")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
