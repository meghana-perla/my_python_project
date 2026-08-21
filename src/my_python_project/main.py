import requests

def fetch_status(url: str) -> int:
    response = requests.get(url)
    return response.status_code

if __name__ == "__main__":
    print(f"Status: {fetch_status('https://api.github.com')}")