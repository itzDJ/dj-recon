from recon.models import Service
from recon.runner import run


def scan(host, port=None):
    """
    run nmap -sV -T4 on the host and return a list of open services

    nmap default ports if none specified
    """
    args = ["nmap", "-sV", "-T4"]
    if port:
        args += ["-p", str(port)]
    args.append(host)

    output = run(args)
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
