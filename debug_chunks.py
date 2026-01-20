from scapy.all import *
import base64

pcap_file = r"C:\Users\skarthi\Downloads\ctf\aec351A50D.pcap"

def analyze_chunks():
    print("Reading PCAP...")
    packets = rdpcap(pcap_file)
    
    unique_queries = []
    seen = set()
    
    print("Extracting queries in order...")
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
                            
                            if "doh.tcs.com" in qname:
                                if qname not in seen:
                                    unique_queries.append(qname)
                                    seen.add(qname)
                except:
                    pass
    
    print(f"Captured {len(unique_queries)} chunks.")
    
    full_b64 = ""
    print("\n--- CHUNK ANALYSIS ---")
    for i, q in enumerate(unique_queries):
        sub = q.replace(".doh.tcs.com", "")
        print(f"Chunk {i}: {sub} (len={len(sub)})")
        full_b64 += sub
        
    print(f"\nTotal concatenated length: {len(full_b64)}")
    
    # Try decoding with padding adjustments
    for i in range(5):
        try:
            padded = full_b64 + "=" * i
            decoded = base64.b64decode(padded)
            print(f"\n[+] SUCCESS with {i} padding chars!")
            
            with open('exfil_fixed.bin', 'wb') as f:
                f.write(decoded)
                
            text = decoded.decode('utf-8', errors='replace')
            print("--- DECODED TEXT ---")
            print(text)
            
            if "HQX" in text:
                print("\n[!!!] FLAG FOUND [!!!]")
            break
        except Exception as e:
            pass # print(f"Padding {i} failed: {e}")

if __name__ == "__main__":
    analyze_chunks()
