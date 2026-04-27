import requests

SERVER_URL = "http://127.0.0.1:5000/log"

def send_log(data):
    try:
        requests.post(SERVER_URL, json=data)
    except:
        pass