from scapy.all import *
import base64
import re

pcap_file = r"C:\Users\skarthi\Downloads\ctf\aec351A50D.pcap"

def solve():
    print("Reading PCAP...")
    packets = rdpcap(pcap_file)
    
    unique_queries = []
    seen = set()
    
    # Extract in order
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
                            
                            # Standardize collection
                            if "doh.tcs.com" in qname:
                                # Sometimes duplicate packets appear
                                # In TCP stream, order matters.
                                if qname not in seen:
                                    unique_queries.append(qname)
                                    seen.add(qname)
                except:
                    pass
    
    # Combine all chunks
    full_str = ""
    for q in unique_queries:
        sub = q.replace(".doh.tcs.com", "")
        full_str += sub

    print(f"Full Base64 string length: {len(full_str)}")
    
    # Try decoding the whole thing
    try:
        decoded = base64.b64decode(full_str).decode('utf-8', errors='ignore')
        print(f"\n--- Full Decoded Content ---")
        print(decoded)
        
        # Look for flag
        flag = re.search(r'HQX\{[^}]+\}', decoded)
        if flag:
            print(f"\n[+] FLAG FOUND: {flag.group(0)}")
            with open('flag.txt', 'w') as f:
                f.write(flag.group(0))
    except Exception as e:
        print(f"Error decoding full string: {e}")

    # Fallback: Try decoding individual chunks to find fragments
    print("\n--- Searching chunks for flag fragments ---")
    combined_decoded = ""
    for q in unique_queries:
        sub = q.replace(".doh.tcs.com", "")
        try:
            # Need to pad base64
            padding = len(sub) % 4
            if padding:
                sub += "=" * (4 - padding)
            chunk_dec = base64.b64decode(sub).decode('utf-8', errors='ignore')
            combined_decoded += chunk_dec
            # print(f"Chunk: {chunk_dec}")
        except:
            pass
            
    print("\n--- Combined Chunk Decoding ---")
    print(combined_decoded)
    
    flag = re.search(r'HQX\{[^}]+\}', combined_decoded)
    if flag:
        print(f"\n[+] FLAG FOUND IN COMBINED: {flag.group(0)}")
        with open('flag.txt', 'w') as f:
            f.write(flag.group(0))

if __name__ == "__main__":
    solve()
