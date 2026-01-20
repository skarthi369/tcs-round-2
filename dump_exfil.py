from scapy.all import *
import base64
import re

pcap_file = r"C:\Users\skarthi\Downloads\ctf\aec351A50D.pcap"

def analyze_exfil():
    print("Reading PCAP...")
    packets = rdpcap(pcap_file)
    
    # Using a list to preserve order of appearance
    unique_queries = []
    seen = set()
    
    print("Extracting queries...")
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
    
    print(f"Extracted {len(unique_queries)} query chunks.")
    
    full_b64 = ""
    for q in unique_queries:
        sub = q.replace(".doh.tcs.com", "")
        full_b64 += sub
        
    print(f"Total Base64 length: {len(full_b64)}")
    
    try:
        decoded = base64.b64decode(full_b64)
        print(f"Successfully decoded {len(decoded)} bytes.")
        
        with open('exfil.bin', 'wb') as f:
            f.write(decoded)
        print("Written to exfil.bin")
        
        # ASCII preview
        text = decoded.decode('utf-8', errors='replace')
        print("\n--- CONTENT PREVIEW ---")
        print(text[:1000])
        
        print("\n--- KEYWORD SEARCH ---")
        keywords = ["HQX", "flag", "Flag", "pass"]
        for k in keywords:
            if k in text:
                print(f"Found '{k}' at index {text.find(k)}")
                snippet = text[max(0, text.find(k)-50): min(len(text), text.find(k)+100)]
                print(f"Context: ...{snippet}...")
                
    except Exception as e:
        print(f"Error decoding: {e}")

if __name__ == "__main__":
    analyze_exfil()
