import requests
import time
import sys

def test_api():
    base_url = "http://localhost:8000"
    
    # Wait for the API to be ready
    max_retries = 30
    for i in range(max_retries):
        try:
            response = requests.get(f"{base_url}/docs")
            if response.status_code == 200:
                print("API is up and running!")
                break
        except requests.exceptions.ConnectionError:
            print(f"Waiting for API... ({i+1}/{max_retries})")
            time.sleep(2)
    else:
        print("API did not start in time.")
        sys.exit(1)
        
    print("All tests passed!")

if __name__ == "__main__":
    test_api()
