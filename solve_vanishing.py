import requests

url = 'http://challenge.tcshackquest.com:12960/'

try:
    # Disable redirect following to see the first response clearly
    r = requests.get(url, allow_redirects=False)
    
    with open('vanishing_output.txt', 'w', encoding='utf-8') as f:
        f.write('--- STATUS CODE ---\n')
        f.write(str(r.status_code) + '\n\n')
        
        f.write('--- HEADERS ---\n')
        for k, v in r.headers.items():
            f.write(f'{k}: {v}\n')
            
        f.write('\n--- COOKIES ---\n')
        for k, v in r.cookies.items():
            f.write(f'{k}: {v}\n')
            
        f.write('\n--- CONTENT ---\n')
        f.write(r.text)
        
    print('Output written to vanishing_output.txt')

except Exception as e:
    print(f'Error: {e}')
