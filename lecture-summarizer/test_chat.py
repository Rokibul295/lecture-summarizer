import requests
import json

def test_chat():
    print("Testing /chat endpoint...")
    try:
        response = requests.post(
            "http://localhost:8001/chat",
            json={"message": "Hello", "context": ""},
            stream=True
        )
        print("Status code:", response.status_code)
        print("Headers:", response.headers)
        for chunk in response.iter_content(chunk_size=None):
            if chunk:
                print(chunk.decode('utf-8'), end='', flush=True)
        print("\n--- Stream Finished ---")
    except Exception as e:
        print("Error:", e)

test_chat()
