import time
import urllib.request

from config import load_config


def check_site(url, timeout):
    """Return True when the site answers with a status below 400."""
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return response.status < 400
    except OSError:
        return False


def notify(webhook, url):
    """Post a down alert to Slack. Does nothing when no webhook is set."""
    if webhook:
        data = ('{"text": "%s is down"}' % url).encode()
        urllib.request.urlopen(urllib.request.Request(webhook, data=data), timeout=10)


def main():
    config = load_config()
    while True:
        for url in config["targets"]:
            if not check_site(url, config["timeout"]):
                notify(config["webhook"], url)
        time.sleep(config["interval"])


if __name__ == "__main__":
    main()
