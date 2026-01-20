from scapy.all import *
import base64
import re

pcap_file = r"C:\Users\skarthi\Downloads\ctf\Bb9eB7bfC3.pcap"

def solve_new_pcap():
    packets = rdpcap(pcap_file)
    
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
                            if "doh.tcs.com" in qname and qname not in seen:
                                unique_queries.append(qname)
                                seen.add(qname)
                except:
                    pass

    chunks = []
    chunk_debug = []
    for q in unique_queries:
        sub = q.replace(".doh.tcs.com.", "").replace(".doh.tcs.com", "")
        try:
            pad = len(sub) % 4
            if pad:
                sub += "=" * (4 - pad)
            dec = base64.b64decode(sub).decode('utf-8')
            
            if "HQX" in dec or re.match(r'^[0-9a-fA-F}]+$', dec):
                chunks.append(dec)
                chunk_debug.append(f"{sub} -> {dec}")
        except:
            pass
            
    # Assemble
    start = next((c for c in chunks if "HQX{" in c), "")
    end = next((c for c in chunks if c.endswith("}")), "")
    middles = [c for c in chunks if c != start and c != end]
    
    flag = "UNKNOWN"
    if start and end:
         flag = start + "".join(middles) + end
    
    with open("flag_new.txt", "w") as f:
        f.write(f"Flag: {flag}\n")
        f.write("Chunks:\n")
        for c in chunk_debug:
            f.write(f"- {c}\n")

if __name__ == "__main__":
    solve_new_pcap()
