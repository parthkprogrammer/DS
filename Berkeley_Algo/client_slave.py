import socket
import time

def synchronize_clock(master_address):
    try:
        slave_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        slave_socket.connect(master_address)

        print("=== Berkeley Algorithm - Slave Client ===")
        print(f"Connected to master at {master_address}\n")

        while True:
            # Send local timestamp to master
            local_timestamp = time.time()
            slave_socket.send(str(local_timestamp).encode())
            print(f"Sent local timestamp: {local_timestamp}")

            # Receive synchronized time from master
            synchronized_time = float(slave_socket.recv(1024).decode())
            print(f"Synchronized time received: {synchronized_time}")

            diff = synchronized_time - local_timestamp
            print(f"Clock adjustment needed: {diff:.6f} seconds\n")

            time.sleep(5)

    except Exception as e:
        print(f"Error during synchronization: {e}")

if __name__ == '__main__':
    master_address = ('127.0.0.1', 8080)
    synchronize_clock(master_address)
