import os
import requests

TOKEN = os.environ["BOT_TOKEN"]

def main():
    url = f"https://api.telegram.org/bot{TOKEN}/getMe"
    response = requests.get(url, timeout=15)
    print(response.json())

if __name__ == "__main__":
    main()
