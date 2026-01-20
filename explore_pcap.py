from scapy.all import *
import os

pcap_file = r"C:\Users\skarthi\Downloads\ctf\aec351A50D.pcap"

def analyze_dns():
    if not os.path.exists(pcap_file):
        print(f"File not found: {pcap_file}")
        return

    print("Reading PCAP...")
    packets = rdpcap(pcap_file)
    
    dns_queries = []
    
    print(f"Total packets: {len(packets)}")
    
    for pkt in packets:
        if pkt.haslayer(DNS) and pkt.haslayer(DNSQR):
            query = pkt[DNSQR].qname.decode('utf-8')
            # remove duplicate queries to reduce noise
            if query not in dns_queries:
                dns_queries.append(query)
                
    print("\n--- Unique DNS Queries (First 20) ---")
    for q in dns_queries[:20]:
        print(q)

if __name__ == "__main__":
    analyze_dns()
