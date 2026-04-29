import socket
import os

SAVE_DIR = r"C:\CANFD\CanFD-ADC\File"
FILE_NAME = "udp_log.csv"
PORT = 5005

os.makedirs(SAVE_DIR, exist_ok=True)
file_path = os.path.join(SAVE_DIR, FILE_NAME)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PORT))

print(f"Listening on UDP port {PORT}...")
print(f"Saving to: {file_path}\n")

with open(file_path, "a", buffering=1) as f:
    while True:
        data, addr = sock.recvfrom(1024)

        text = data.decode(errors="ignore").strip()

        print(text)          # debug
        f.write(text + "\n") # exakt vad MCU skickar