from scapy.all import *
import base64

pcap_file = r"C:\Users\skarthi\Downloads\ctf\aec351A50D.pcap"

def solve():
    print("Reading PCAP...")
    packets = rdpcap(pcap_file)
    
    unique_queries = []
    seen = set()
    
    # We need to maintain order to reassemble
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
                            if qname.endswith('.'):
                                qname = qname[:-1]
                            
                            # Filter for our target domain
                            if "doh.tcs.com" in qname:
                                if qname not in seen:
                                    unique_queries.append(qname)
                                    seen.add(qname)
                except:
                    pass
    
    print(f"Found {len(unique_queries)} chunks.")
    
    # Extract subdomains
    chunks = []
    for q in unique_queries:
        # q matches "BASE64.doh.tcs.com"
        # We want "BASE64"
        sub = q.replace(".doh.tcs.com", "")
        chunks.append(sub)
        print(f"Chunk: {sub}")
        
    full_b64 = "".join(chunks)
    print(f"Full Base64: {full_b64}")
    
    try:
        decoded = base64.b64decode(full_b64).decode('utf-8')
        print(f"\nDecoded: {decoded}")
    except Exception as e:
        print(f"\nError decoding: {e}")
        # Try decoding individual chunks just in case
        print("\nDecoding chunks individually:")
        for c in chunks:
            try:
                print(base64.b64decode(c + "==").decode('utf-8'))
            except:
                print(f"[failed: {c}]")

if __name__ == "__main__":
    solve()
