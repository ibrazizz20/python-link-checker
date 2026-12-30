import urllib.request
import urllib.error

def check_links(filename):
    with open(filename, "r") as file:
        for line in file:
            url = line.strip()
            if not url:
                continue
            try:
                response = urllib.request.urlopen(url, timeout=5)
                print(f"[UP]   {url} - Status: {response.getcode()}")
            except urllib.error.HTTPError as e:
                print(f"[DOWN] {url} - HTTP Error: {e.code}")
            except Exception as e:
                print(f"[ERR]  {url} - Reason: {e}")

if __name__ == "__main__":
    check_links("links.txt")
