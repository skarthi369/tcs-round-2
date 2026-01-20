import re

try:
    with open('bAAaE2ACEEfile.enc', 'rb') as f:
        raw_bytes = f.read()
    
    decoded_chars = []
    for b in raw_bytes:
        val = b - 47
        if val < 0:
            decoded_chars.append('?') # Placeholder
        else:
            decoded_chars.append(chr(val))
        
    decoded_str = "".join(decoded_chars)
    
    if "const" in decoded_str:
        print("Success: Decoded JS found.")

    match = re.search(r'\[([\d,\s]+)\]', decoded_str)
    if match:
        array_str = match.group(1)
        # Filter out junk
        nums = [int(x.strip()) for x in array_str.split(',') if x.strip().isdigit()]
        print(f"Extracted {len(nums)} keycodes.")
        print("keycodes =", nums)
        
        flag_chars = []
        for n in nums:
            c = "?"
            if 48 <= n <= 57: c = chr(n) 
            elif 65 <= n <= 90: c = chr(n)
            elif n == 219: c = '{'
            elif n == 221: c = '}'
            elif n == 189: c = '-'
            elif n == 188: c = ',' # Default
            elif n == 187: c = '+' # Default
            elif n == 32: c = ' ' 
            
            # Special keys
            elif n == 20: c = '[CAPS]'
            elif n == 33: c = '[PGUP]'
            elif n == 34: c = '[PGDN]'
            elif n == 17: c = '[CTRL]'
            else: c = f"[{n}]"
            
            flag_chars.append(c)
            
        print("\nStructure:")
        print("".join(flag_chars))
        
    else:
        print("Could not find array.")
        
except Exception as e:
    print(e)
