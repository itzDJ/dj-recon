import argparse
import sys

from recon.ffuf import fuzz
from recon.httpx import probe
from recon.katana import crawl
from recon.nmap import scan
from recon.target import parse_target
from recon.wordlists import find_wordlist


def main():
    parser = argparse.ArgumentParser(
        prog="recon",
        description="Scan a target for open services and hidden web content.",
        usage="%(prog)s [-w WORDLIST] target",
        formatter_class=argparse.RawTextHelpFormatter,
    )
    # fmt comments below prevent ruff from formatting that block
    # fmt: off
    parser.add_argument(
        "target",
        help=(
            "ip       10.10.10.10\n"
            "ip:port  10.10.10.10:8080\n"
            "host     example.com"
        ),
    )
    # fmt: on
    parser.add_argument(
        "-w",
        "--wordlist",
        help="wordlist for ffuf (default: SecLists common.txt, downloaded if missing)",
    )
    args = parser.parse_args()

    try:
        target = parse_target(args.target)
        wordlist = find_wordlist(args.wordlist)
    except (ValueError, FileNotFoundError) as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)

    services = scan(target.host, target.port)
    for service in services:
        print(service)

    webs = probe(target.host, services)
    for web in webs:
        print(web)

    for web in webs:
        for url in crawl(web.url):
            print(url)

    if wordlist:
        for web in webs:
            for found in fuzz(web.url, wordlist):
                print(found)


if __name__ == "__main__":
    main()
