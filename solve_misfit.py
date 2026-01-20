def solve_misfit():
    with open('misfit.txt', 'r') as f:
        content = f.read()
    
    # Extract only letters
    hidden = "".join([c for c in content if not c.isdigit() and c.strip()])
    print(f"Original length: {len(content)}")
    print(f"Hidden info: {hidden}")

if __name__ == "__main__":
    solve_misfit()
