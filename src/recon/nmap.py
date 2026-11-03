from dataclasses import dataclass

from recon.runner import run


@dataclass
class Service:
    port: int
    protocol: str
    name: str
    version: str = ""  # optional field which is why = "" is needed (sets the default in case it's blank)


def scan(host):
    """run nmap -sV on the host and return a list of open services"""
    output = run(["nmap", "-sV", "-T4", host])
    if output is None:
        return []

    services = []
    # splitlines method used over split for easier per-line filtering
    for line in output.splitlines():
        parts = line.split()
        # filter out lines from the nmap scan that aren't related to the open ports and their details
        if len(parts) < 3 or "/" not in parts[0] or parts[1] != "open":
            continue
        port, protocol = parts[0].split("/")
        name = parts[2]
        version = " ".join(parts[3:])
        services.append(Service(int(port), protocol, name, version))
    return services
