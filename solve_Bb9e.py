from scapy.all import *
import base64
import re

pcap_file = r"C:\Users\skarthi\Downloads\ctf\Bb9eB7bfC3.pcap"

def solve_new_pcap():
    print(f"Reading {pcap_file}...")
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

    print(f"Found {len(unique_queries)} unique chunks.")
    
    chunks = []
    print("\n--- Decoded Chunks ---")
    for q in unique_queries:
        sub = q.replace(".doh.tcs.com.", "").replace(".doh.tcs.com", "")
        try:
            pad = len(sub) % 4
            if pad:
                sub += "=" * (4 - pad)
            dec = base64.b64decode(sub).decode('utf-8')
            print(f"Chunk: {sub} -> {dec}")
            
            # Keep parts that look like flag bits
            if "HQX" in dec or re.match(r'^[0-9a-fA-F}]+$', dec):
                chunks.append(dec)
        except:
            pass
            
    # Assemble
    start = next((c for c in chunks if "HQX{" in c), "")
    end = next((c for c in chunks if c.endswith("}")), "")
    middles = [c for c in chunks if c != start and c != end]
    
    print("\n--- Assembly ---")
    if start and end:
        # Try finding the right order for middles
        # Usually they just flow in TCP order, but we collected duplicates.
        # Let's try combining them in appearance order from the filtered list.
        
        # We collected `chunks` in order of appearance in unique_queries.
        # Let's verify that order.
        full_flag = "".join(chunks)
        print(f"Concatenated chunks in order: {full_flag}")
        
        # Also try strict start/end logic
        option1 = start + "".join(middles) + end
        print(f"Option 1 (Start/Middles/End): {option1}")
        
    else:
        print("Could not identify explicit Start/End chunks.")

if __name__ == "__main__":
    solve_new_pcap()
