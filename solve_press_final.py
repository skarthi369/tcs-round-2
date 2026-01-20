import re

def solve_press():
    print("Reading bAAaE2ACEEfile.enc...")
    try:
        with open('bAAaE2ACEEfile.enc', 'rb') as f:
            data = f.read()
            
        # Apply shift -47 (modulo 256)
        decoded_bytes = bytes([(b - 47) % 256 for b in data])
        
        # Decode to string (Latin-1 to preserve bytes as chars if needed, but UTF-8 is likely)
        try:
            decoded_text = decoded_bytes.decode('utf-8')
        except:
            decoded_text = decoded_bytes.decode('latin-1')
            
        # print("Snippet:", decoded_text[:100])
        
        # Look for the array
        match = re.search(r'\[([\d,\s]+)\]', decoded_text)
        if match:
            array_content = match.group(1)
            nums = [int(x.strip()) for x in array_content.split(',') if x.strip().isdigit()]
            print(f"Found {len(nums)} keycodes.")
            
            # Reconstruct flag
            res = ""
            for n in nums:
                # Standard ASCII mapping
                if 32 <= n <= 126:
                    # Special overrides for this CTF based on previous learnings
                    if n == 219: res += '{'
                    elif n == 221: res += '}'
                    elif n == 189: res += '-'
                    elif n == 187: res += '+'
                    elif n == 188: res += ','
                    elif n == 186: res += ';'
                    elif n == 190: res += '.'
                    # Standard chars
                    elif 48 <= n <= 57: res += chr(n)
                    elif 65 <= n <= 90: res += chr(n)
                    # Lowercase? (Usually keycodes are upper)
                    # Let's just try chr(n) for everything else in range for now
                    else:
                        # Map some common controls
                        pass
                else:
                    pass
            
            print("\n--- Keycode Mapping ---")
            # Refined mapping
            final_res = ""
            for n in nums:
                if 48 <= n <= 57: final_res += chr(n)
                elif 65 <= n <= 90: final_res += chr(n)
                elif n == 219: final_res += '{'
                elif n == 221: final_res += '}'
                elif n == 189: final_res += '-'
                elif n == 187: final_res += '=' # Using = instead of +
                elif n == 188: final_res += '<' # Using < instead of ,
                elif n == 190: final_res += '>' # Using > instead of .
                elif n == 191: final_res += '?' # Using ?
                elif n == 186: final_res += ':' 
                elif n == 222: final_res += '"'
                elif n == 32: final_res += ' '
                else: final_res += '' # Skip unknown
            
            print("Candidate 1 (Strict):", final_res)
            
            # Alternate Check
            final_res_2 = ""
            for n in nums:
                if n == 187: final_res_2 += '+'
                elif n == 188: final_res_2 += ','
                elif n == 190: final_res_2 += '.'
                elif 48 <= n <= 57: final_res_2 += chr(n)
                elif 65 <= n <= 90: final_res_2 += chr(n)
                elif n == 219: final_res_2 += '{'
                elif n == 221: final_res_2 += '}'
                elif n == 189: final_res_2 += '-'
                else: final_res_2 += ''
            print("Candidate 2 (Standard):", final_res_2)
            
            # The flag the user said was wrong: HQX{66F,E7A-D259-28BBD4B-33DDD30598747E+E}
            # Maybe the ',' was wrong?
            # Maybe '28BBD4B' was a typo on my part?
            
        else:
            print("No array found.")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    solve_press()
