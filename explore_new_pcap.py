from scapy.all import *
from collections import Counter

pcap_file = r"C:\Users\skarthi\Downloads\ctf\Bb9eB7bfC3.pcap"

def explore():
    print(f"Reading {pcap_file}...")
    try:
        packets = rdpcap(pcap_file)
    except FileNotFoundError:
        print("File not found.")
        return

    print(f"Total packets: {len(packets)}")

    # Protocol Stats
    protos = []
    ports = []
    dns_queries = []

    for pkt in packets:
        if IP in pkt:
            protos.append(pkt[IP].proto)
            if TCP in pkt:
                ports.append(f"TCP:{pkt[TCP].dport}")
            if UDP in pkt:
                ports.append(f"UDP:{pkt[UDP].dport}")
        
        if pkt.haslayer(DNS) and pkt.haslayer(DNSQR):
            qname = pkt[DNSQR].qname.decode('utf-8', errors='ignore')
            dns_queries.append(qname)

    print("\nTop Ports:")
    for p, c in Counter(ports).most_common(10):
        print(f"{p}: {c}")

    print("\nTop DNS Queries:")
    for q, c in Counter(dns_queries).most_common(10):
        print(f"{q}: {c}")

if __name__ == "__main__":
    explore()
