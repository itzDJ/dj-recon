import argparse
import shutil
import sys
from datetime import datetime
from pathlib import Path

from recon.ffuf import fuzz
from recon.httpx import probe
from recon.katana import crawl
from recon.nmap import scan
from recon.output import print_banner, print_header, print_result
from recon.target import parse_target
from recon.wordlists import find_wordlist


def main():
    parser = argparse.ArgumentParser(
        prog="recon",
        description="Scan a target for open services and hidden web content.",
        usage="%(prog)s target [-w WORDLIST]",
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

    # the other tools all need nmap's results
    if shutil.which("nmap") is None:
        print("error: nmap is required", file=sys.stderr)
        sys.exit(1)

    try:
        target = parse_target(args.target)
        wordlist = find_wordlist(args.wordlist)
    except (ValueError, FileNotFoundError) as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)

    date = datetime.now().strftime("%Y-%m-%d-%H%M")  # e.g., 2026-12-10-1830
    name = f"{target.host}_{target.port}" if target.port else target.host
    with open(Path.home() / f"recon-{name}-{date}.txt", "w") as log:
        print_banner(log)

        print_header("port scan (nmap)", log)
        services = scan(target.host, target.port)
        for service in services:
            fields = [
                f"{service.port}/{service.protocol}",
                service.name,
                service.version,
            ]
            # skip empty fields so there are no stray " | "
            print_result(" | ".join(f for f in fields if f), log)
        if not services:
            print_result("no open ports found", log)

        # skip httpx if nmap finds no open ports
        webs = []
        if services:
            print_header("web probe (httpx)", log)
            webs = probe(target.host, services)
            for web in webs:
                fields = [str(web.status), web.url, web.title, ", ".join(web.tech)]
                print_result(" | ".join(f for f in fields if f), log)
            # if httpx runs but returns no web ports
            if not webs and shutil.which("httpx"):
                print_result("no web ports found", log)

        # skip katana and ffuf if httpx finds no web ports
        if webs:
            print_header("sitemap (katana)", log)
            for web in webs:
                for url in crawl(web.url):
                    print_result(url, log)

            if wordlist:
                print_header("dir discovery (ffuf)", log)
                for web in webs:
                    php = any(t.startswith("PHP") for t in web.tech)
                    # sort by status so 200s come first and 500s last
                    for found in sorted(
                        fuzz(web.url, wordlist, php), key=lambda f: f.status
                    ):
                        line = f"{found.status} | {found.url} | {found.size} bytes"
                        if found.redirect:
                            line += f" | redirect: {found.redirect}"
                        print_result(line, log)

    print(f"\nsaved to {log.name}")


if __name__ == "__main__":
    main()
