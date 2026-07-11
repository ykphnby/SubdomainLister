"""
import requests

target_input = "google.com"

with open("subdomainlist.txt", "r") as subdomain_list:
    try:
       for word in subdomain_list:
           word = word.strip()
           print(word)
           url = "http://" + word + "." + target_input
           response = requests.get(url)
           if response.status_code == 200:
               print("Bağlantı Başarılı...")
           elif response.status_code == 404:
               print("Bağlantı Başarısız...")
           elif response.status_code == 500:
               print("Sunucu Hatası")
    except requests.exceptions.ConnectionError:
        print("Bağlantı Hatası")
"""
import requests

def make_request(url):
    try:
        return requests.get(url)
    except requests.exceptions.ConnectionError:
        pass

target_input = "google.com"

with open("subdomainlist.txt", "r") as subdomain_list:
    for word in subdomain_list:
        word = word.strip()
        print(word)
        url = "http://" + word + "." + target_input
        response = make_request(url)
        if response:
            print("Found Subdomain ---->" + url)


