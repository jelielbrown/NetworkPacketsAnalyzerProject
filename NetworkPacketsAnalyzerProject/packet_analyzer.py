# AUTHOR: Jeliel Brown
from packet_parser import parse_packets
from compute_metrics import compute_all_metrics

def analyze_file(input_file):
	packets = parse_packets(input_file)
	results = compute_all_metrics(packets)
	print(f"\n===RESULTS FOR {input_file}===")
	for key, value in results.items():
		print(f"{key}: {value}")

def main():
	files = [
		"Node1_filtered.txt",
		"Node2_filtered.txt",
		"Node3_filtered.txt",
		"Node4_filtered.txt"
	]
	for file in files:
		analyze_file(file)

if __name__ == "__main__":
	main()


