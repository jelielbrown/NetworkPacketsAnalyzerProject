# AUTHOR: Jeliel Brown

from collections import defaultdict
import math

def load_parsed_packets(input_file):
    packets = []
    with open(input_file, "r") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) != 8:
                continue
            try:
                packets.append({
                    "timestamp": float(parts[0]),
                    "src_ip": parts[1],
                    "dst_ip": parts[2],
                    "type": parts[3],
                    "seq": int(parts[4]),
                    "frame_size": int(parts[5]),
                    "payload_size": int(parts[6]),
                    "ttl": int(parts[7])
                })
            except ValueError:
                continue
    return packets


def save_metrics(metrics, output_file):
    with open(output_file, "w") as f:
        for key, value in metrics.items():
            f.write(f"{key}: {value}\n")


def process_all_nodes(num_nodes=4):
    for i in range(1, num_nodes + 1):
        input_file = f"Node{i}_parsed.txt"
        output_file = f"Node{i}_metrics.txt"
        try:
            packets = load_parsed_packets(input_file)
            metrics = compute_all_metrics(packets)
            save_metrics(metrics, output_file)
            print(f"{input_file} → metrics saved to {output_file}")
        except FileNotFoundError:
            print(f"Skipping {input_file} (file not found)")

def separate_packets(packets):
    requests = []
    replies = []
    for p in packets:
        if p["type"] == "request":
            requests.append(p)
        elif p["type"] == "reply":
            replies.append(p)
    return requests, replies


def match_packets(requests, replies):
    reply_lookup = {}
    for r in replies:
        reply_lookup[r["seq"]] = r
    matched_pairs = []
    for req in requests:
        seq = req["seq"]
        if seq in reply_lookup:
            matched_pairs.append((req, reply_lookup[seq]))
    return matched_pairs

# DATA METRICS

def compute_data_metrics(requests, replies):
    metrics = {}
    metrics["total_requests"] = len(requests)
    metrics["total_replies"] = len(replies)
    metrics["request_bytes"] = sum(p["frame_size"] for p in requests)
    metrics["reply_bytes"] = sum(p["frame_size"] for p in replies)
    metrics["request_payload_bytes"] = sum(p["payload_size"] for p in requests)
    metrics["reply_payload_bytes"] = sum(p["payload_size"] for p in replies)
    return metrics

# TIME METRICS

def compute_time_metrics(matched_pairs):
    rtts = []
    for req, rep in matched_pairs:
        rtt = rep["timestamp"] - req["timestamp"]
        if rtt >= 0:
            rtts.append(rtt)
    metrics = {}
    if rtts:
        metrics["avg_rtt"] = sum(rtts) / len(rtts)
        metrics["min_rtt"] = min(rtts)
        metrics["max_rtt"] = max(rtts)
    else:
        metrics["avg_rtt"] = 0
        metrics["min_rtt"] = 0
        metrics["max_rtt"] = 0
    return metrics

# THROUGHPUT + GOODPUT

def compute_throughput(matched_pairs):
    if not matched_pairs:
        return {"throughput": 0, "goodput": 0}
    start_time = min(req["timestamp"] for req, _ in matched_pairs)
    end_time = max(rep["timestamp"] for _, rep in matched_pairs)
    duration = end_time - start_time

    if duration <= 0:
        return {"throughput": 0, "goodput": 0}

    total_bytes = sum(req["frame_size"] + rep["frame_size"] for req, rep in matched_pairs)
    payload_bytes = sum(req["payload_size"] for req, _ in matched_pairs)
    throughput = total_bytes / duration
    goodput = payload_bytes / duration

    return {
        "throughput": throughput,
        "goodput": goodput
    }

# HOP COUNT

def compute_hop_count(requests):
    # this is an approximation using TTL, assume initial TTL is 64, 128, or 255
    def estimate_hops(ttl):
        if ttl <= 64:
            return 64 - ttl
        elif ttl <= 128:
            return 128 - ttl
        else:
            return 255 - ttl

    hops = [estimate_hops(p["ttl"]) for p in requests if "ttl" in p]
    if hops:
        return sum(hops) / len(hops)
    return 0

# MASTER FUNCTION

def compute_all_metrics(packets):
    requests, replies = separate_packets(packets)
    matched_pairs = match_packets(requests, replies)
    results = {}
    results.update(compute_data_metrics(requests, replies))
    results.update(compute_time_metrics(matched_pairs))
    results.update(compute_throughput(matched_pairs))
    results["avg_hop_count"] = compute_hop_count(requests)
    return results
    
if __name__ == "__main__":
	process_all_nodes()
