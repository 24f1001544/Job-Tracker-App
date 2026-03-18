import urllib.request
import urllib.error
import json

req = urllib.request.Request(
    'http://localhost:5000/api/auth/register',
    data=json.dumps({"email": "test@test.com", "password": "password"}).encode('utf-8'),
    headers={'Content-Type': 'application/json'}
)

try:
    response = urllib.request.urlopen(req)
    print("Success:", response.read())
except urllib.error.HTTPError as e:
    print("Error:", e.code)
    print("Body:", e.read().decode('utf-8'))
except Exception as e:
    print("Exception:", e)
