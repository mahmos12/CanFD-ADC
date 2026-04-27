import socket
import time
import os

# === CONFIG ===
SAVE_DIR = r"C:\Aanalys\CanFD-ADC\File"
FILE_NAME = "udp_log.csv"
PORT = 5005

# skapa mapp
os.makedirs(SAVE_DIR, exist_ok=True)

file_path = os.path.join(SAVE_DIR, FILE_NAME)

# UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PORT))

print(f"Listening on UDP port {PORT}...\n")
print(f"Saving to: {file_path}\n")

with open(file_path, "a", buffering=1) as f:
    while True:
        data, addr = sock.recvfrom(1024)

        try:
            text = data.decode(errors="ignore").strip()
        except:
            text = str(data)

        timestamp = time.strftime("%H:%M:%S")

        # terminal
        print(f"[{timestamp}] {addr[0]} -> {text}")

        # file
        f.write(f"{timestamp},{addr[0]},{text}\n")