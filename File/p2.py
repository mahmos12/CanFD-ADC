import matplotlib.pyplot as plt
import numpy as np

file_path = r"udp_log.csv"

node1 = []
node2 = []
node3 = []

# --- NYTT: seq storage ---
seq1_list = []
seq2_list = []
seq3_list = []

# Läs data
with open(file_path, "r") as f:
    for line in f:
        data = line.strip()

        try:
            tokens = data.split()
            if len(tokens) < 3:
                continue

            # --- NODE 1 ---
            if "ID:0x101" in data:
                seq = int(tokens[1].split(":")[1])
                values = list(map(int, tokens[2:]))

                seq1_list.append(seq)
                node1.extend(values)

            # --- NODE 2 ---
            elif "ID:0x102" in data:
                seq = int(tokens[1].split(":")[1])
                values = list(map(int, tokens[2:]))

                seq2_list.append(seq)
                node2.extend(values)

            # --- NODE 3 ---
            elif "ID:0x103" in data:
                seq = int(tokens[1].split(":")[1])
                values = list(map(int, tokens[2:]))

                seq3_list.append(seq)
                node3.extend(values)

        except:
            continue


# ---- ANALYS (original) ----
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


# ---- NYTT: SEQ ANALYS ----
def analyze_seq(name, seq_list):
    if len(seq_list) < 2:
        print(f"\n{name}: no seq data")
        return

    lost = 0

    for i in range(1, len(seq_list)):
        diff = seq_list[i] - seq_list[i-1]

        if diff > 1:
            lost += (diff - 1)

        elif diff < 0:
            print(f"{name}: OUT OF ORDER at index {i}")

    print(f"\n{name} SEQ:")
    print("  packets:", len(seq_list))
    print("  lost   :", lost)

    loss_rate = 100 * lost / (len(seq_list) + lost)
    print(f"  loss % :", round(loss_rate, 4))


analyze_seq("\n0x101", seq1_list)
analyze_seq("\n0x102", seq2_list)
analyze_seq("\n0x103", seq3_list)


# # ---- PLOT (ECG-style Full signal) ----
# plt.figure(figsize=(12,5))
# plt.plot(node1, label="0x101")
# plt.plot(node2, label="0x102")
# plt.plot(node3, label="0x103")
# plt.legend()
# plt.grid()
# plt.title("Full signal (overview)")
# plt.show()


# # Zoom
# plt.figure(figsize=(12,5))
# plt.plot(node1[:40000], label="0x101")
# plt.plot(node2[:40000], label="0x102")
# plt.plot(node3[:40000], label="0x103")
# plt.legend()
# plt.grid()
# plt.title("Zoom (signalform)")
# plt.show()
