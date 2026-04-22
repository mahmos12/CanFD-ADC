import socket
import time
import os

# skapa mapp
os.makedirs(r"C:\CAN\File", exist_ok=True)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", 5005))

print("Listening on UDP port 5005...\n")

file_path = r"C:\CAN\File\udp_log.csv"

with open(file_path, "a") as f:
    while True:
        data, addr = sock.recvfrom(1024)
        text = data.decode(errors="ignore").strip()

        timestamp = time.strftime("%H:%M:%S")

        # terminal output 
        print(f"[{timestamp}] {addr[0]} -> {text}")

        # fil output
        f.write(f"{timestamp},{addr[0]},{text}\n")