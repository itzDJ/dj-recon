import json

from recon.models import Web
from recon.runner import run


def probe(host, services):
    """probe the open ports with httpx and return details of web ports"""
    if not services:
        return []

    targets = ",".join(f"{host}:{service.port}" for service in services)
    output = run(
        [
            "httpx",
            "-target",
            targets,
            "-tech-detect",
            "-json",
            "-silent",
            "-disable-update-check",
        ]
    )
    if not output:
        return []

    results = []
    for line in output.splitlines():
        data = json.loads(line)
        results.append(
            Web(
                # .get() defaults to prevent crashing if httpx doesn't find them
                data["url"],
                data.get("status_code", 0),
                data.get("title", ""),
                data.get("webserver", ""),
                data.get("tech", []),
            )
        )
    return results
