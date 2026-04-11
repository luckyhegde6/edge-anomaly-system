import requests
import redis

def check_api():
    try:
        return requests.get("http://localhost:5000/data").status_code == 200
    except:
        return False

def check_redis():
    try:
        r = redis.Redis(host="localhost", port=6379)
        return r.ping()
    except:
        return False

def check_picoclaw():
    try:
        return requests.get("http://127.0.0.1:18790").status_code == 200
    except:
        return False

if __name__ == "__main__":
    print("API:", check_api())
    print("Redis:", check_redis())
    print("PicoClaw:", check_picoclaw())