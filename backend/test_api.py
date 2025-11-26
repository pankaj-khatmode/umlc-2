import requests
import time

BASE_URL = "http://localhost:8000"

def test_python():
    print("Testing Python...")
    payload = {
        "language": "python",
        "code": "print('Hello from Python')"
    }
    response = requests.post(f"{BASE_URL}/execute", json=payload)
    result = response.json()
    assert result["stdout"].strip() == "Hello from Python"
    assert result["exit_code"] == 0
    print("Python: PASS")

def test_cpp():
    print("Testing C++...")
    payload = {
        "language": "cpp",
        "code": "#include <iostream>\nint main() { std::cout << \"Hello from C++\"; return 0; }"
    }
    response = requests.post(f"{BASE_URL}/execute", json=payload)
    result = response.json()
    try:
        assert result["stdout"].strip() == "Hello from C++"
        assert result["exit_code"] == 0
        print("C++: PASS")
    except AssertionError:
        print(f"C++: FAIL. Result: {result}")
        raise

def test_timeout():
    print("Testing Timeout...")
    payload = {
        "language": "python",
        "code": "import time\ntime.sleep(6)"
    }
    response = requests.post(f"{BASE_URL}/execute", json=payload)
    result = response.json()
    assert result["exit_code"] == 124
    assert "timeout" in result["stderr"].lower()
    print("Timeout: PASS")

if __name__ == "__main__":
    # Wait for server to start
    print("Waiting for server...")
    for _ in range(10):
        try:
            requests.get(f"{BASE_URL}/languages")
            break
        except:
            time.sleep(1)
    
    test_python()
    test_cpp()
    test_timeout()
