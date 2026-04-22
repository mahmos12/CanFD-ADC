import matplotlib.pyplot as plt
import numpy as np

file_path = r"udp_log.csv"

node1 = []
node2 = []
node3 = []

# Läs data
with open(file_path, "r") as f:
    for line in f:
        data = line.strip()

        if "ID:0x101" in data:
            values = list(map(int, data.split()[2:]))
            node1.extend(values)

        elif "ID:0x102" in data:
            values = list(map(int, data.split()[2:]))
            node2.extend(values)

        elif "ID:0x103" in data:
            values = list(map(int, data.split()[2:]))
            node3.extend(values)

# ---- ANALYS ----
print("Count:")
print("0x101:", len(node1))
print("0x102:", len(node2))
print("0x103:", len(node3))

print("\nMean:")
print("0x101:", np.mean(node1))
print("0x102:", np.mean(node2))
print("0x103:", np.mean(node3))

print("\nMin/Max:")
print("0x101:", min(node1), max(node1))
print("0x102:", min(node2), max(node2))
print("0x103:", min(node3), max(node3))


# # ---- PLOT (ECG-style Full signal) ----
# plt.figure(figsize=(12,5))

# plt.plot(node1, label="0x101")
# plt.plot(node2, label="0x102")
# plt.plot(node3, label="0x103")

# plt.legend()
# plt.grid()
# plt.title("Full signal (overview)")
# plt.show()

#Zoom- liten del av signalen form, brus, rytm------------------------------------------------------
# plt.figure(figsize=(12,5))

# plt.plot(node1[:5000], label="0x101")
# plt.plot(node2[:5000], label="0x102")
# plt.plot(node3[:5000], label="0x103")

# plt.legend()
# plt.grid()
# plt.title("Zoom (signalform)")
# plt.show()


# # ---- EXTRA: DIFFERENCE (hur mycket två signaler skiljer sig) ----

# diff = [a - b for a, b in zip(node1[:5000], node2[:5000])]

# plt.figure(figsize=(12,4))
# plt.plot(diff)
# plt.title("Difference 0x101 - 0x102")
# plt.grid()
# plt.show()