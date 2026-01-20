import base64

chunks = [
    "SFFYe2U0M2NkOTlk",  # Start: HQX{...
    "NzZhZDUwOGU",       # Middle
    "YmE2YzkzN2Y",       # Middle
    "YzMxYzUzOWN9"       # End: ...}
]

print("--- Decoding Chunks ---")
decoded_parts = []
for c in chunks:
    try:
        # Pad if needed
        pad = len(c) % 4
        if pad:
            c += "=" * (4 - pad)
        dec = base64.b64decode(c).decode('utf-8')
        print(f"{c} -> {dec}")
        decoded_parts.append(dec)
    except Exception as e:
        print(f"{c} -> Error: {e}")

print("\n--- Possible Flags ---")
# Start is definitely index 0
# End is definitely index 3
start = decoded_parts[0]
end = decoded_parts[3]
m1 = decoded_parts[1]
m2 = decoded_parts[2]

# Order 1: Start + m1 + m2 + End
f1 = start + m1 + m2 + end
print(f"Option 1: {f1}")

# Order 2: Start + m2 + m1 + End
f2 = start + m2 + m1 + end
print(f"Option 2: {f2}")

# Write Option 1 to flag.txt as primary guess
with open('flag.txt', 'w') as f:
    f.write(f1)
