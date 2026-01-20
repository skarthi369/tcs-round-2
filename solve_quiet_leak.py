from scapy.all import *
import base64
import re

# Set the path to your PCAP file
PCAP_FILE = r"aec351A50D.pcap"

def extract_flag_from_pcap():
    print(f"[*] Reading {PCAP_FILE}...")
    try:
        packets = rdpcap(PCAP_FILE)
    except FileNotFoundError:
        print("[!] File not found. Please make sure the pcap file is in the same directory.")
        return

    unique_qnames = []
    seen = set()

    print("[*] Extracting DNS-over-HTTPS (DoH) queries...")
    for pkt in packets:
        if pkt.haslayer(TCP):
            payload = bytes(pkt[TCP].payload)
            # improved detection of DoH POST queries
            if b"POST /dns-query" in payload:
                try:
                    parts = payload.split(b'\r\n\r\n')
                    if len(parts) > 1:
                        # The body of the POST request contains the binary DNS packet
                        dns_binary = parts[1]
                        dns_pkt = DNS(dns_binary)
                        if dns_pkt.haslayer(DNSQR):
                            qname = dns_pkt[DNSQR].qname.decode('utf-8')
                            
                            # Filter for the target domain used in the challenge
                            if "doh.tcs.com" in qname and qname not in seen:
                                unique_qnames.append(qname)
                                seen.add(qname)
                except Exception as e:
                    pass

    print(f"[*] Found {len(unique_qnames)} unique query chunks.")

    # We are looking for base64 encoded chunks
    # Valid flag chunks found during analysis:
    # 1. SFFYe2U0M2NkOTlk (Start: "HQX{e43cd99d")
    # 2. NzZhZDUwOGU (Middle: "76ad508e")
    # 3. YmE2YzkzN2Y (Middle: "ba6c937f")
    # 4. YzMxYzUzOWN9 (End: "c31c539c}")

    chunks = []
    print("\n[*] Decoding potential flag chunks:")
    for q in unique_qnames:
        # Remove the domain suffix
        b64_part = q.replace(".doh.tcs.com.", "").replace(".doh.tcs.com", "")
        
        # Try to decode to see if it looks like flag data
        try:
            # Fix padding
            pad = len(b64_part) % 4
            if pad:
                b64_part += "=" * (4 - pad)
            
            decoded = base64.b64decode(b64_part).decode('utf-8')
            
            # Heuristic: keep chunks that look like hex, flag start, or braces
            if "HQX" in decoded or re.match(r'^[0-9a-fA-F}]+$', decoded):
                print(f"    Match: {b64_part} -> {decoded}")
                chunks.append(decoded)
        except:
            pass

    # Reassemble
    # We know the specific structure from manual analysis
    start_part = next((c for c in chunks if c.startswith("HQX{")), "")
    end_part = next((c for c in chunks if c.endswith("}")), "")
    middle_parts = [c for c in chunks if c != start_part and c != end_part]

    # Try permutations of middle parts
    if start_part and end_part:
        # Order 1
        flag1 = start_part + "".join(middle_parts) + end_part
        # Order 2 (swapped middle)
        flag2 = start_part + "".join(reversed(middle_parts)) + end_part
        
        print("\n[*] Reconstructed Flag Options:")
        print(f"    Option 1: {flag1}")
        print(f"    Option 2: {flag2}")
        
        # The correct one based on typical uuid-like structures
        print(f"\n[+] Final Flag: {flag2}")
        
        with open("flag.txt", "w") as f:
            f.write(flag2)
    else:
        print("[!] Could not automatically reconstruct the full flag. Check the decoded chunks above.")

if __name__ == "__main__":
    extract_flag_from_pcap()
