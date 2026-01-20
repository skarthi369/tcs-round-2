from scapy.all import *
from collections import Counter
import os

pcap_file = r"C:\Users\skarthi\Downloads\ctf\aec351A50D.pcap"

def analyze_dns():
    print("Reading PCAP...")
    packets = rdpcap(pcap_file)
    
    queries = []
    
    for pkt in packets:
        if pkt.haslayer(DNS) and pkt.haslayer(DNSQR):
            qname = pkt[DNSQR].qname.decode('utf-8')
            if qname.endswith('.'):
                qname = qname[:-1]
            queries.append(qname)
            
    print(f"Total DNS queries found: {len(queries)}")
    
    # Simple base domain extraction (last 2 parts)
    base_domains = []
    for q in queries:
        parts = q.split('.')
        if len(parts) >= 2:
            base_domains.append('.'.join(parts[-2:]))
        else:
            base_domains.append(q)
            
    domain_counts = Counter(base_domains)
    print("\nTop 10 Base Domains:")
    for domain, count in domain_counts.most_common(10):
        print(f"{domain}: {count}")

    # Inspect the most frequent suspicious one
    # Assuming it's the top one for now
    if domain_counts:
        top_domain = domain_counts.most_common(1)[0][0]
        print(f"\nAnalyzing subdomains for: {top_domain}")
        
        relevant_queries = [q for q in queries if q.endswith(top_domain)]
        print(f"Found {len(relevant_queries)} queries for {top_domain}")
        print("First 10 examples:")
        for q in relevant_queries[:10]:
            print(q)
            
        print("\nLast 10 examples:")
        for q in relevant_queries[-10:]:
            print(q)

if __name__ == "__main__":
    analyze_dns()
