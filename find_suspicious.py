from scapy.all import *
import re

pcap_file = r"C:\Users\skarthi\Downloads\ctf\aec351A50D.pcap"

def analyze_dns():
    print("Reading PCAP...")
    packets = rdpcap(pcap_file)
    
    suspicious_queries = []
    
    for pkt in packets:
        if pkt.haslayer(DNS) and pkt.haslayer(DNSQR):
            qname = pkt[DNSQR].qname.decode('utf-8')
            if qname.endswith('.'):
                qname = qname[:-1]
                
            # Filter for likely exfiltration traffic
            # 1. Length > 20
            # 2. Contains long subdomain payload
            parts = qname.split('.')
            if len(parts) >= 3:
                subdomain = parts[0]
                if len(subdomain) > 15:
                    suspicious_queries.append(qname)
    
    print(f"\nFound {len(suspicious_queries)} suspicious queries.")
    
    seen = set()
    unique_suspicious = []
    for q in suspicious_queries:
        if q not in seen:
            unique_suspicious.append(q)
            seen.add(q)
            
    print(f"Unique suspicious queries: {len(unique_suspicious)}")
    print("\nSample queries:")
    for q in unique_suspicious[:50]:
        print(q)

if __name__ == "__main__":
    analyze_dns()
