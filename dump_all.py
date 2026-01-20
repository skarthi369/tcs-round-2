from scapy.all import *

pcap_file = r"C:\Users\skarthi\Downloads\ctf\aec351A50D.pcap"

def extract_all():
    print("Reading PCAP...")
    packets = rdpcap(pcap_file)
    
    unique_queries = set()
    
    for pkt in packets:
        if pkt.haslayer(DNS) and pkt.haslayer(DNSQR):
            qname = pkt[DNSQR].qname.decode('utf-8')
            unique_queries.add(qname)
            
    with open('all_queries.txt', 'w') as f:
        for q in sorted(unique_queries):
            f.write(q + '\n')
            
    print(f"Dumped {len(unique_queries)} unique queries to all_queries.txt")

if __name__ == "__main__":
    extract_all()
