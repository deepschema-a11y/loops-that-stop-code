"""outage_check.py - probe a dependency before starting a run that needs it."""
import urllib.error
import urllib.request

def healthy(url, opener=urllib.request.urlopen, timeout=5):
    try:
        with opener(url, timeout=timeout) as response:
            return 200 <= response.status < 300
    except (urllib.error.URLError, OSError, ValueError):
        return False

if __name__ == "__main__":
    print(healthy("not-a-url"))
