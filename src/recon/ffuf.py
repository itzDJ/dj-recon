import json

from recon.models import FoundPath
from recon.runner import run


def fuzz(url, wordlist, php=False):
    """brute force paths on the site with ffuf and return the ones that exist"""
    # fmt: off
    command = [
        "ffuf",
        "-u", f"{url}/FUZZ",  # ffuf swaps FUZZ for each word in the list
        "-w", str(wordlist),
        "-ac",  # filter out fake "not found" pages that return 200
        "-json",  # print each found path as one line of json
        "-maxtime", "300",  # give up after 5 minutes
    ]
    # fmt: on
    if php:
        command += ["-e", ".php"]  # also try word.php, plain word is still tried
    output = run(command)
    if not output:
        return []

    results = []
    seen = set()
    for line in output.splitlines():
        # if ffuf errors it prints its help text here too, so only read the json lines
        if not line.startswith("{"):
            continue
        data = json.loads(line)
        # -e .php can try the same url twice (index + .php and index.php)
        if data["url"] in seen:
            continue
        seen.add(data["url"])
        results.append(
            FoundPath(
                data["url"],
                data["status"],
                data["length"],  # response size in bytes, helps spot duplicates
                data.get("redirectlocation", ""),  # where a 301/302 points, else ""
            )
        )
    return results
