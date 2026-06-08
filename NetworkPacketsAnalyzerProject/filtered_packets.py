def filter_packets(input_file, output_file):
    filtered = []

    with open(input_file, "r") as f:
        for line in f:
            parts = line.strip().split()

            # Skip malformed lines
            if len(parts) < 8:
                continue

            try:
                timestamp = float(parts[0])
                src_ip = parts[1]
                dst_ip = parts[2]
                icmp_type = int(parts[3])
                seq = int(parts[4])
                frame_size = int(parts[5])
                payload_size = int(parts[6])
                ttl = int(parts[7])
            except ValueError:
                continue

            # Keep only Echo Request (8) and Reply (0)
            if icmp_type in (8, 0):
                packet_type = "request" if icmp_type == 8 else "reply"

                filtered.append(
                    f"{timestamp} {src_ip} {dst_ip} {packet_type} {seq} {frame_size} {payload_size} {ttl}\n"
                )

    # Write filtered output
    with open(output_file, "w") as f:
        f.writelines(filtered)

    print(f"{input_file} → {len(filtered)} packets saved to {output_file}")


def process_all_nodes(num_nodes=4):
    for i in range(1, num_nodes + 1):
        input_file = f"node{i}_raw.txt"
        output_file = f"Node{i}_filtered.txt"

        try:
            filter_packets(input_file, output_file)
        except FileNotFoundError:
            print(f"Skipping {input_file} (file not found)")


if __name__ == "__main__":
    process_all_nodes()
