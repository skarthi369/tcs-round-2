from scapy.all import *

pcap_file = r"C:\Users\skarthi\Downloads\ctf\aec351A50D.pcap"

def inspect_tcp():
    print("Reading PCAP...")
    packets = rdpcap(pcap_file)
    
    print("\n--- HTTP/TCP Payload Inspection ---")
    for pkt in packets:
        if pkt.haslayer(TCP):
            payload = bytes(pkt[TCP].payload)
            if len(payload) > 0:
                # Try to decode as text if possible
                try:
                    text = payload.decode('utf-8', errors='ignore')
                    # Look for HTTP methods or DNS keywords
                    if "GET " in text or "POST " in text or "dns" in text.lower():
                         print(f"\n[Packet {pkt.summary()}]")
                         print(f"Src: {pkt[IP].src}:{pkt[TCP].sport} -> Dst: {pkt[IP].dst}:{pkt[TCP].dport}")
                         # Print first 200 chars
                         clean_text = ''.join([c if c.isprintable() else '.' for c in text])
                         print(f"Payload: {clean_text[:300]}")
                except:
                    pass

if __name__ == "__main__":
    inspect_tcp()
