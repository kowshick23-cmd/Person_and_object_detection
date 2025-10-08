print("=== ESP32-CAM Image Endpoint Test ===")
print("Testing different image endpoints...")

import urllib.request
import urllib.error

base_url = 'http://10.145.191.165'
endpoints = ['/capture', '/cam.jpg', '/photo', '/image', '/stream', '/cam-lo.jpg', '/cam-hi.jpg']

for endpoint in endpoints:
    url = base_url + endpoint
    try:
        print(f"\nTesting: {url}")
        response = urllib.request.urlopen(url, timeout=10)
        content_type = response.headers.get('Content-Type', 'Unknown')
        content_length = response.headers.get('Content-Length', 'Unknown')
        
        print(f"✅ SUCCESS!")
        print(f"   Status: {response.getcode()}")
        print(f"   Content-Type: {content_type}")
        print(f"   Content-Length: {content_length}")
        
        if 'image' in content_type.lower():
            print(f"   🎯 PERFECT! This is an image endpoint!")
        
        response.close()
        
    except urllib.error.HTTPError as e:
        print(f"❌ HTTP Error: {e.code} - {e.reason}")
    except urllib.error.URLError as e:
        print(f"❌ Connection Error: {e.reason}")
    except Exception as e:
        print(f"❌ Other Error: {e}")

print("\n=== Test completed! ===")
print("Use the endpoint marked with 🎯 in your python.py file")