from scapy.all import *
import struct

pcap_file = r"C:\Users\skarthi\Downloads\ctf\aec351A50D.pcap"

def extract_doh():
    print("Reading PCAP...")
    packets = rdpcap(pcap_file)
    
    print("\n--- extracting DoH queries ---")
    for pkt in packets:
        if pkt.haslayer(TCP):
            payload = bytes(pkt[TCP].payload)
            
            # Look for the HTTP POST body
            if b"POST /dns-query" in payload:
                try:
                    # Find the double newline usually separating headers and body in HTTP/1.x
                    # or just blindly look for the DNS header if it's there.
                    # DNS header starts with ID (2 bytes) then Flags (2 bytes).
                    # But DoH body *is* the DNS wire format.
                    
                    # Split by \r\n\r\n to find body
                    parts = payload.split(b'\r\n\r\n')
                    if len(parts) > 1:
                        dns_binary = parts[1]
                        
                        # Parse with Scapy DNS
                        # Warning: Scapy might struggle if incomplete, but let's try
                        dns_pkt = DNS(dns_binary)
                        
                        if dns_pkt.haslayer(DNSQR):
                            qname = dns_pkt[DNSQR].qname.decode('utf-8')
                            print(f"DoH Query Found: {qname}")
                except Exception as e:
                    print(f"Error parsing: {e}")

if __name__ == "__main__":
    extract_doh()
