from scapy.all import *

pcap_file = r"C:\Users\skarthi\Downloads\ctf\Bb9eB7bfC3.pcap"

def extract_new_doh():
    print(f"Reading {pcap_file}...")
    try:
        packets = rdpcap(pcap_file)
    except FileNotFoundError:
        print("File not found")
        return
    
    unique_queries = []
    seen = set()
    
    for pkt in packets:
        if pkt.haslayer(TCP):
            payload = bytes(pkt[TCP].payload)
            if b"POST /dns-query" in payload:
                try:
                    parts = payload.split(b'\r\n\r\n')
                    if len(parts) > 1:
                        dns_binary = parts[1]
                        dns_pkt = DNS(dns_binary)
                        if dns_pkt.haslayer(DNSQR):
                            qname = dns_pkt[DNSQR].qname.decode('utf-8')
                            if qname not in seen:
                                unique_queries.append(qname)
                                seen.add(qname)
                except:
                    pass
                    
    print("\n--- Extracted Queries form new PCAP ---")
    for q in unique_queries:
        print(q)

if __name__ == "__main__":
    extract_new_doh()
