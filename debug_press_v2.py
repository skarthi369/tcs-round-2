import re

def debug_press():
    try:
        with open('bAAaE2ACEEfile.enc', 'rb') as f:
            data = f.read()
            
        print(f"File size: {len(data)} bytes")
        
        # Try shift -47
        decoded_bytes = bytes([(b - 47) % 256 for b in data])
        
        try:
            text = decoded_bytes.decode('utf-8')
            print("\n--- Decoded (UTF-8) Start ---")
            print(text[:500])
        except:
            print("\n[!] UTF-8 Decode Failed")
            text = decoded_bytes.decode('latin-1')
            print("\n--- Decoded (Latin-1) Start ---")
            print(text[:500])

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    debug_press()
