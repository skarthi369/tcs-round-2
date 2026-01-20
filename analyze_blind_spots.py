import requests

def analyze_blind_spots():
    url = "http://challenge.tcshackquest.com:24013"
    print(f"Checking {url}...")
    try:
        r = requests.get(url)
        print(f"Status Code: {r.status_code}")
        print("Headers:")
        for k, v in r.headers.items():
            print(f"  {k}: {v}")
        print("\nPage Content Snippet:")
        print(r.text[:500])
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    analyze_blind_spots()
