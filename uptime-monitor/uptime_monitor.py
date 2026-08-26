import requests 
import datetime
def check_site(url):
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print(f"UP: {url} | {datetime.datetime.now()}")
        else:
            print(f"DOWN: {url} | {datetime.datetime.now()}")
    except:
        print(f"ERROR: {url} | {datetime.datetime.now()}")
sites = ["https://google.com", "https://github.com", "https://bystc98.github.io"]
for site in sites:
        check_site(site)