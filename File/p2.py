import numpy as np
import matplotlib.pyplot as plt

file_path = r"udp_log.csv"

# =========================
# DATA CONTAINERS
# =========================
node1, node2, node3 = [], [], []
ts1, ts2, ts3 = [], [], []
seq1_list, seq2_list, seq3_list = [], [], []

# =========================
# READ FILE
# =========================
with open(file_path, "r") as f:
    for line in f:
        data = line.strip()

        try:
            tokens = data.split()
            if len(tokens) < 4:
                continue

            ts = int(tokens[0].split(":")[1])
            can_id = tokens[1]

            if can_id == "ID:0x101":
                seq = int(tokens[2].split(":")[1])
                values = list(map(int, tokens[3:]))

                ts1.append(ts)
                seq1_list.append(seq)
                node1.extend(values)

            elif can_id == "ID:0x102":
                seq = int(tokens[2].split(":")[1])
                values = list(map(int, tokens[3:]))

                ts2.append(ts)
                seq2_list.append(seq)
                node2.extend(values)

            elif can_id == "ID:0x103":
                seq = int(tokens[2].split(":")[1])
                values = list(map(int, tokens[3:]))

                ts3.append(ts)
                seq3_list.append(seq)
                node3.extend(values)

        except:
            continue

# =========================
# BASIC SIGNAL ANALYSIS
# =========================
def basic_stats(name, data):
    if len(data) == 0:
        print(f"{name}: no data")
        return

    print(f"\n{name} SIGNAL:")
    print("  count:", len(data))
    print("  mean :", np.mean(data))
    print("  min  :", np.min(data))
    print("  max  :", np.max(data))


basic_stats("0x101", node1)
basic_stats("0x102", node2)
basic_stats("0x103", node3)

# =========================
# SEQUENCE ANALYSIS
# =========================
def analyze_seq(name, seq_list):
    if len(seq_list) < 2:
        print(f"\n{name}: no seq data")
        return

    lost = 0

    for i in range(1, len(seq_list)):
        diff = seq_list[i] - seq_list[i - 1]

        if diff > 1:
            lost += (diff - 1)
        elif diff < 0:
              continue

    print(f"\n{name} SEQ:")
    print("  packets:", len(seq_list))
    print("  lost   :", lost)

    loss_rate = 100 * lost / (len(seq_list) + lost)
    print("  loss % :", round(loss_rate, 6))


analyze_seq("0x101", seq1_list)
analyze_seq("0x102", seq2_list)
analyze_seq("0x103", seq3_list)

# =========================
# JITTER ANALYSIS
# =========================
def get_delta(ts_list):
    if len(ts_list) < 2:
        return np.array([])

    ts = np.array(ts_list, dtype=np.uint32)
    delta = (ts[1:] - ts[:-1]).astype(np.uint32)

    return delta.astype(np.float64)


def analyze_jitter(name, ts_list):
    delta = get_delta(ts_list)

    if len(delta) == 0:
        print(f"\n{name}: no jitter data")
        return

    delta = delta[delta < 1_000_000]

    print(f"\n{name} TIMING (µs):")
    print("  samples:", len(delta))
    print("  average:", np.mean(delta))
    print("  fastest:", np.min(delta))
    print("  slowest:", np.max(delta))
    print("  variation (std):", np.std(delta))


analyze_jitter("0x101", ts1)
analyze_jitter("0x102", ts2)
analyze_jitter("0x103", ts3)

# =========================
# WINDOWED TIMING
# =========================
def jitter_over_time(name, ts_list, window=200):
    delta = get_delta(ts_list)

    if len(delta) < window:
        print(f"{name}: not enough data")
        return

    delta = delta[delta < 1_000_000]

    fastest, slowest, variation = [], [], []

    for i in range(0, len(delta) - window, window):
        chunk = delta[i:i + window]

        fastest.append(np.min(chunk))
        slowest.append(np.max(chunk))
        variation.append(np.max(chunk) - np.min(chunk))

    avg = np.mean(delta)

    plt.figure(figsize=(12, 5))

    plt.plot(fastest, label="Fastest time (µs)")
    plt.plot(slowest, label="Slowest time (µs)")
    plt.plot(variation, label="Variation (jitter µs)")

    plt.axhline(avg, linestyle="--", label=f"Average ≈ {int(avg)} µs")

    plt.xlabel("Time windows")
    plt.ylabel("Time (microseconds)")
    plt.title(f"{name} Timing Stability")

    plt.legend()
    plt.grid()
    plt.tight_layout()
    plt.show()


jitter_over_time("0x101", ts1)
jitter_over_time("0x102", ts2)
jitter_over_time("0x103", ts3)

# =========================
# SIGNAL PLOTS
# =========================
# plt.figure(figsize=(12, 5))
# plt.plot(node1, label="Node 0x101")
# plt.plot(node2, label="Node 0x102")
# plt.plot(node3, label="Node 0x103")
# plt.legend()
# plt.grid()
# plt.title("Signal Overview")
# plt.xlabel("Samples")
# plt.ylabel("Value")
# plt.show()

plt.figure(figsize=(12, 5))
plt.plot(node1[:50000], label="Node 0x101")
plt.plot(node2[:50000], label="Node 0x102")
plt.plot(node3[:50000], label="Node 0x103")
plt.legend()
plt.grid()
plt.title("Signal (Zoom)")
plt.xlabel("Samples")
plt.ylabel("Value")
plt.show()

# =========================
# JITTER PLOT
# =========================
delta1 = get_delta(ts1)
delta2 = get_delta(ts2)
delta3 = get_delta(ts3)

delta1 = delta1[delta1 < 1_000_000]
delta2 = delta2[delta2 < 1_000_000]
delta3 = delta3[delta3 < 1_000_000]

avg = np.mean(delta1)

plt.figure(figsize=(12, 5))
plt.plot(delta1, label="Node 0x101")
plt.plot(delta2, label="Node 0x102")
plt.plot(delta3, label="Node 0x103")

plt.axhline(avg, linestyle="--", label=f"Average ≈ {int(avg)} µs")

plt.xlabel("Message index")
plt.ylabel("Time between messages (µs)")
plt.title("Message Timing (Jitter)")

plt.legend()
plt.grid()
plt.tight_layout()
plt.show()