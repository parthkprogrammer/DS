class RingAlgorithm:
    def __init__(self, total):
        self.total = total
        self.coordinator = total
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

    def init_election(self, pid):
        if not self.processes[pid-1]:
            print(f"P{pid} is down, cannot initiate election.")
            return

        active_list = [pid]
        temp = pid % self.total

        print(f"\nP{pid} starts election, sends list: {active_list}")

        # Traverse ring until we return to initiator
        while temp != pid - 1:
            if self.processes[temp]:
                active_list.append(temp + 1)
                print(f"P{temp+1} forwards list: {active_list}")
            temp = (temp + 1) % self.total

        self.coordinator = max(active_list)
        print(f"\n✅ P{pid} declares P{self.coordinator} as the new coordinator!")


def main():
    ring = None
    while True:
        print("\n=== Ring Algorithm ===")
        print("1. Create processes")
        print("2. Display processes")
        print("3. Bring process UP")
        print("4. Bring process DOWN")
        print("5. Run election")
        print("6. Exit")
        choice = int(input("Enter choice: "))

        if choice == 1:
            n = int(input("Enter number of processes: "))
            ring = RingAlgorithm(n)
        elif choice == 2:
            ring.display()
        elif choice == 3:
            pid = int(input("Enter process ID to bring up: "))
            ring.up_process(pid)
        elif choice == 4:
            pid = int(input("Enter process ID to bring down: "))
            ring.down_process(pid)
        elif choice == 5:
            pid = int(input("Enter process ID to initiate election: "))
            ring.init_election(pid)
        elif choice == 6:
            print("Exiting...")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
