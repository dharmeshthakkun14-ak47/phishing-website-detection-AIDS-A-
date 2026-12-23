from urllib.parse import urlparse
from ipaddress import ip_address
import re


def extract_features(url):
    parsed = urlparse(url)
    domain = parsed.hostname or ""

    try:
        ip_address(domain)
        is_ip = 1
    except ValueError:
        is_ip = 0

    features = [
        len(url),
        len(domain),
        is_ip,
        max(len(domain.split(".")) - 2, 0),
        int(bool(re.search(r"%[0-9a-fA-F]{2}", url))),
        sum(c.isalpha() for c in url),
        sum(c.isdigit() for c in url),
        url.count("="),
        url.count("?"),
        url.count("&"),
        int(parsed.scheme == "https")
    ]

    return features
