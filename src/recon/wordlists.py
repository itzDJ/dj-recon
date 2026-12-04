import os
import sys
import urllib.request
from pathlib import Path

COMMON = "Discovery/Web-Content/common.txt"
URL = f"https://raw.githubusercontent.com/danielmiessler/SecLists/master/{COMMON}"

LOCAL_PATHS = [
    Path("/usr/share/seclists") / COMMON,
    Path("/usr/share/wordlists/seclists") / COMMON,
    Path("/opt/SecLists") / COMMON,
    Path("/opt/seclists") / COMMON,
    Path.home() / "SecLists" / COMMON,
    Path.home() / "tools/SecLists" / COMMON,
    Path("/usr/share/wordlists/dirb/common.txt"),  # kali without seclists
]

CACHE_DIR = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "recon"


def find_wordlist(path=None):
    """
    return a wordlist for ffuf: -w if given, else local SecLists, else a cached/downloaded copy

    returns None if nothing is found and the download fails
    """
    if path:
        if not Path(path).is_file():
            raise FileNotFoundError(f"wordlist not found: {path}")
        return Path(path)

    for wordlist in LOCAL_PATHS:
        if wordlist.is_file():
            return wordlist

    cached = CACHE_DIR / "common.txt"
    if cached.is_file():
        return cached
    return fetch(cached)


def fetch(dest):
    """download SecLists common.txt to dest, return dest (or None if it fails)"""
    print(f"info: downloading wordlist to {dest}", file=sys.stderr)
    # write to .tmp then rename to .txt after successful download
    tmp = dest.with_suffix(".tmp")
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(URL, timeout=15) as response:
            tmp.write_bytes(response.read())
        tmp.replace(dest)
    except OSError as e:
        print(
            f"warning: couldn't download wordlist ({e}), skipping ffuf", file=sys.stderr
        )
        tmp.unlink(missing_ok=True)
        return None
    return dest
