import urllib.request

# Quick test
print("Testing ESP32-CAM endpoints...")

urls = [
    'http://10.145.191.165/capture',
    'http://10.145.191.165/cam-lo.jpg',
    'http://10.145.191.165/cam-hi.jpg'
]

for url in urls:
    try:
        print(f"Testing: {url}")
        response = urllib.request.urlopen(url, timeout=3)
        print(f"SUCCESS! Content-Type: {response.headers.get('Content-Type')}")
        break
    except Exception as e:
        print(f"Failed: {e}")

print("Done!")