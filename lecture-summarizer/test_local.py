import requests
try:
    print("Sending request to app.py")
    response = requests.post("http://127.0.0.1:8001/chat", json={"message":"test", "context":""}, stream=True)
    print("Status:", response.status_code)
    for line in response.iter_content(chunk_size=1):
        print(line.decode('utf-8'), end='', flush=True)
except Exception as e:
    print("Error:", e)
