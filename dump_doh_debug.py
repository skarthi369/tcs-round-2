from scapy.all import *

pcap_file = r"C:\Users\skarthi\Downloads\ctf\aec351A50D.pcap"

def dump_all_doh_qnames():
    packets = rdpcap(pcap_file)
    
    unique_qnames = []
    seen = set()
    
    print(f"Total packets: {len(packets)}")
    
    for i, pkt in enumerate(packets):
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
                                unique_qnames.append(qname)
                                seen.add(qname)
                                # print(f"[{i}] Found: {qname}")
                except Exception as e:
                    pass # print(f"Error packet {i}: {e}")

    with open('doh_debug.txt', 'w') as f:
        for q in unique_qnames:
            f.write(q + '\n')
            
    print(f"Dumped {len(unique_qnames)} unique DoH queries to doh_debug.txt")

if __name__ == "__main__":
    dump_all_doh_qnames()
