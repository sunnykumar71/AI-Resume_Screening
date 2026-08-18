import urllib.request
import urllib.error
import urllib.parse
import json
import time

BASE_URL = "http://127.0.0.1:8000"

def wait_for_server():
    for _ in range(10):
        try:
            req = urllib.request.Request(f"{BASE_URL}/")
            with urllib.request.urlopen(req) as response:
                if response.status == 200:
                    print("Server is up!")
                    return True
        except Exception:
            time.sleep(1)
    print("Server failed to start in time.")
    return False

def test_auth():
    if not wait_for_server():
        return

    # Test Signup
    print("Testing Signup...")
    signup_data = json.dumps({"email": "test@example.com", "password": "password123"}).encode("utf-8")
    req = urllib.request.Request(f"{BASE_URL}/signup", data=signup_data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as response:
            print(f"Signup Status: {response.status}")
    except urllib.error.HTTPError as e:
        print(f"Signup Status: {e.code}")
        body = e.read().decode('utf-8')
        if e.code == 400 and "already registered" in body:
            print("User already exists, proceeding to login.")
        else:
            print(f"Signup failed: {body}")

    # Test Login
    print("\nTesting Login...")
    login_data = urllib.parse.urlencode({"username": "test@example.com", "password": "password123"}).encode("utf-8")
    req = urllib.request.Request(f"{BASE_URL}/login", data=login_data, headers={"Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req) as response:
            print(f"Login Status: {response.status}")
            response_data = json.loads(response.read().decode("utf-8"))
            token = response_data.get("access_token")
            print("Login successful, token received.")
    except urllib.error.HTTPError as e:
        print(f"Login failed with status {e.code}: {e.read().decode('utf-8')}")
        return
    
    # Test Protected Endpoint
    print("\nTesting Protected Endpoint (History)...")
    req = urllib.request.Request(f"{BASE_URL}/analysis/history/", headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(req) as response:
            print(f"History Status: {response.status}")
            print("Protected endpoint access successful!")
    except urllib.error.HTTPError as e:
        print(f"Failed to access protected endpoint with status {e.code}: {e.read().decode('utf-8')}")

if __name__ == "__main__":
    test_auth()
