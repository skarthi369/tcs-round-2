from scapy.all import *
from collections import Counter

pcap_file = r"C:\Users\skarthi\Downloads\ctf\aec351A50D.pcap"

def analyze_protocols():
    print("Reading PCAP...")
    packets = rdpcap(pcap_file)
    
    ports = []
    protos = []
    
    for pkt in packets:
        if IP in pkt:
            p = pkt[IP].proto
            protos.append(p)
            if TCP in pkt:
                ports.append(f"TCP:{pkt[TCP].dport}")
                ports.append(f"TCP:{pkt[TCP].sport}")
            elif UDP in pkt:
                ports.append(f"UDP:{pkt[UDP].dport}")
                ports.append(f"UDP:{pkt[UDP].sport}")
                
    print("\nTop Ports:")
    for p, c in Counter(ports).most_common(10):
        print(f"{p}: {c}")
        
    print(f"\nTotal Packets: {len(packets)}")
    
    # Check for DNS TXT specifically
    txt_queries = 0
    for pkt in packets:
        if pkt.haslayer(DNSQR):
            if pkt[DNSQR].qtype == 16: # TXT record
                txt_queries += 1
                print(f"TXT Query: {pkt[DNSQR].qname.decode('utf-8')}")
                
    print(f"\nTotal TXT queries: {txt_queries}")

if __name__ == "__main__":
    analyze_protocols()
