import urllib.request
import urllib.error
import sys

print("Starting ESP32-CAM endpoint test...")
sys.stdout.flush()

# Test different ESP32-CAM endpoints
base_url = 'http://10.145.191.165'
endpoints = [
    '/cam-hi.jpg',
    '/cam-lo.jpg', 
    '/cam-mid.jpg',
    '/cam.jpg',
    '/capture',
    '/capture.jpg',
    '/photo',
    '/photo.jpg',
    '/image',
    '/image.jpg',
    '/'
]

print("Testing ESP32-CAM endpoints...")
print(f"Base URL: {base_url}")
print("-" * 50)

for endpoint in endpoints:
    url = base_url + endpoint
    try:
        print(f"Testing: {url}")
        response = urllib.request.urlopen(url, timeout=5)
        print(f"✅ SUCCESS: {url} - Status: {response.getcode()}")
        print(f"   Content-Type: {response.headers.get('Content-Type', 'Unknown')}")
        print(f"   Content-Length: {response.headers.get('Content-Length', 'Unknown')}")
        response.close()
    except urllib.error.HTTPError as e:
        print(f"❌ HTTP Error: {url} - {e.code} {e.reason}")
    except urllib.error.URLError as e:
        print(f"❌ URL Error: {url} - {e.reason}")
    except Exception as e:
        print(f"❌ Other Error: {url} - {e}")
    print()

print("Testing completed!")