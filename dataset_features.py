"""URL-only features, calculated the way the PhiUSIIL dataset calculates them.

It only reads the text of the URL. It never opens the website.
"""
import re
from ipaddress import ip_address
from urllib.parse import urlparse

FEATURE_NAMES = [
    "URLLength", "DomainLength", "IsDomainIP", "NoOfSubDomain",
    "HasObfuscation", "NoOfObfuscatedChar", "ObfuscationRatio",
    "NoOfLettersInURL", "LetterRatioInURL", "NoOfDegitsInURL",
    "DegitRatioInURL", "NoOfEqualsInURL", "NoOfQMarkInURL",
    "NoOfAmpersandInURL", "NoOfOtherSpecialCharsInURL",
    "SpacialCharRatioInURL", "IsHTTPS",
]


def is_ip_domain(host):
    try:
        ip_address(host)
        return 1
    except ValueError:
        # Also 1 if the host STARTS with an IP address
        return int(bool(re.match(r"(?:\d{1,3}\.){3}\d{1,3}\.", host)))


def extract_features(url, drop_last=False):
    """Return a dictionary of the 17 features.

    drop_last=True is only for comparing with the dataset.
    """
    # Add // if there is no scheme, so the domain can still be found
    has_scheme = re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*://", url)
    try:
        parsed = urlparse(url if has_scheme else "//" + url)
        netloc = parsed.netloc
        host = parsed.hostname or ""
    except ValueError:
        netloc, host = "", ""

    text = re.sub(r"https?://|www\.", "", url)
    length = len(url)
    if drop_last:
        text = text[:-1]
        length -= 1
    length = max(length, 1)  # avoids dividing by zero

    letters = sum(c.isalpha() for c in text)
    digits = sum(c.isdigit() for c in text)
    all_special = sum(not c.isalnum() for c in text)
    other_special = sum(not c.isalnum() and c not in "=?%" for c in text)
    obfuscated = 3 * len(re.findall(r"%[0-9]{2}", url[:-1] if drop_last else url))

    return {
        "URLLength": length,
        "DomainLength": len(netloc),
        "IsDomainIP": is_ip_domain(host),
        "NoOfSubDomain": max(len(netloc.split(".")) - 2, 0),
        "HasObfuscation": int(obfuscated > 0),
        "NoOfObfuscatedChar": obfuscated,
        "ObfuscationRatio": round(obfuscated / length, 3),
        "NoOfLettersInURL": letters,
        "LetterRatioInURL": round(letters / length, 3),
        "NoOfDegitsInURL": digits,
        "DegitRatioInURL": round(digits / length, 3),
        "NoOfEqualsInURL": text.count("="),
        "NoOfQMarkInURL": text.count("?"),
        "NoOfAmpersandInURL": text.count("%"),  # the dataset counts % here
        "NoOfOtherSpecialCharsInURL": other_special,
        "SpacialCharRatioInURL": round(all_special / length, 3),
        "IsHTTPS": int("https" in url),
    }