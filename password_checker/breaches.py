import hashlib
import requests

def check_pwned(password: str) -> bool:
    """
    Uses Have I Been Pwned API to check if the password appears in breaches.
    Implements k-anonymity (only sending first 5 chars of SHA1 hash).
    Returns True if password is found in leaks.
    """

    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix = sha1[:5]
    suffix = sha1[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    try:
        response = requests.get(url, timeout=3)
        # DEBUG LOG
        print(f"[DEBUG] HIBP API status: {response.status_code}")  

    except Exception as e:
        print(f"[DEBUG] HIBP API error: {e}")  
        return False  # API unreachable → skip

    # If API didn't return 200, treat as no result
    if response.status_code != 200:
        print("[DEBUG] API did not return 200, skipping breach check.")  
        return False

    hashes = (line.split(":") for line in response.text.splitlines())

    return any(h[0] == suffix for h in hashes)