import re

try:
    with open('bAAaE2ACEEfile.enc', 'rb') as f:
        raw_bytes = f.read()
    
    # Try -47 shift
    decoded_chars = []
    for b in raw_bytes:
        # We need to handle this as byte or char? 
        # The prompt said shift of 47.
        # file content seems to be ascii.
        # Let's try simple sub 47.
        decoded_chars.append(chr(b - 47))
        
    decoded_str = "".join(decoded_chars)
    
    if "const" in decoded_str:
        print("Success: Decoded JS found.")
    else:
        print("Warning: 'const' not found. Check shift.")

    # Extract array
    # Looking for [72, 81, ...]
    match = re.search(r'\[([\d,\s]+)\]', decoded_str)
    if match:
        array_str = match.group(1)
        nums = [int(x.strip()) for x in array_str.split(',') if x.strip()]
        print(f"Extracted {len(nums)} keycodes.")
        print("keycodes =", nums)
        
        # Mapping logic
        # Standard JS KeyCode -> Char found in typical UUID flags
        # 0-9 (48-57) -> 0-9
        # A-Z (65-90) -> A-Z
        # { (219)
        # } (221)
        # - (189)
        # + or = (187)
        # , (188)
        
        # Suspicious ones: 
        # 33 (PageUp), 34 (PageDown), 20 (CapsLock), 17 (Ctrl), 16 (Shift)
        
        flag_chars = []
        for n in nums:
            c = "?"
            if 48 <= n <= 57: c = chr(n) # 0-9
            elif 65 <= n <= 90: c = chr(n) # A-Z
            elif n == 219: c = '{'
            elif n == 221: c = '}'
            elif n == 189: c = '-'
            elif n == 188: c = ',' # or <
            elif n == 187: c = '+' # or =
            elif n == 32: c = ' ' # Space
            
            # Map suspicious/special keys to placeholders to see structure
            elif n == 20: c = '[CAPS]'
            elif n == 33: c = '[PGUP]'
            elif n == 34: c = '[PGDN]'
            elif n == 17: c = '[CTRL]'
            else: c = f"[{n}]"
            
            flag_chars.append(c)
            
        print("\nFlag Structure:")
        print("".join(flag_chars))
        
    else:
        print("Could not find array in decoded string.")
        
except Exception as e:
    print(e)
