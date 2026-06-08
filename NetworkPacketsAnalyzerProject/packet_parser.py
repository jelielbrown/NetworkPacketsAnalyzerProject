# Anuj Agrawal

def parse_packets(input_file):
    packets = []

    with open(input_file, "r") as f:
        for line in f:
            parts = line.strip().split()

            # Skip bad lines
            if len(parts) != 8:
                continue

            try:
                packet = {
                    "timestamp": float(parts[0]),
                    "src_ip": parts[1],
                    "dst_ip": parts[2],
                    "type": parts[3],  # "request" or "reply"
                    "seq": int(parts[4]),
                    "frame_size": int(parts[5]),
                    "payload_size": int(parts[6]),
                    "ttl": int(parts[7])
                }

                packets.append(packet)

            except ValueError:
                continue

    return packets


def save_parsed_packets(packets, output_file):
    with open(output_file, "w") as f:
        for p in packets:
            line = f"{p['timestamp']} {p['src_ip']} {p['dst_ip']} {p['type']} {p['seq']} {p['frame_size']} {p['payload_size']} {p['ttl']}\n"
            f.write(line)


def process_all_nodes(num_nodes=4):
    for i in range(1, num_nodes + 1):
        input_file = f"Node{i}_filtered.txt"
        output_file = f"Node{i}_parsed.txt"

        try:
            packets = parse_packets(input_file)
            save_parsed_packets(packets, output_file)
            print(f"{input_file} → {len(packets)} packets saved to {output_file}")
        except FileNotFoundError:
            print(f"Skipping {input_file} (file not found)")


if __name__ == "__main__":
    process_all_nodes()
