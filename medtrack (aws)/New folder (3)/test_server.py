import urllib.request
import urllib.error

try:
    response = urllib.request.urlopen('http://localhost:5000', timeout=5)
    content = response.read().decode('utf-8')
    print("✅ Server is WORKING!")
    print(f"✅ Status Code: {response.status}")
    print(f"✅ Content Length: {len(content)} bytes")
    if "MedTrack" in content:
        print("✅ MedTrack page loaded successfully!")
    else:
        print("⚠️  Page loaded but MedTrack content not found")
except urllib.error.URLError as e:
    print(f"❌ Server is NOT accessible: {e}")
except Exception as e:
    print(f"❌ Error: {e}")
