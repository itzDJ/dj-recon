import argparse
import sys

from recon.nmap import scan
from recon.target import parse_target


def main():
    parser = argparse.ArgumentParser(
        prog="recon",
        description="Scan a target for open services and hidden web content.",
        usage="%(prog)s target",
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
    args = parser.parse_args()

    try:
        target = parse_target(args.target)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)

    for service in scan(target.host):
        print(service)


if __name__ == "__main__":
    main()
