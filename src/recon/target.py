from dataclasses import dataclass


@dataclass
class Target:
    host: str
    port: int | None = None


def parse_target(text):
    text = text.strip()
    if ":" in text:
        host, _, port_text = text.rpartition(":")
        port = _parse_port(port_text)
    else:
        host, port = text, None

    if not host:
        raise ValueError("empty host")
    return Target(host, port)


def _parse_port(port_text):
    """helper for parse_target"""
    if not port_text.isdigit():
        raise ValueError(f"port must be a number: {port_text}")
    port = int(port_text)
    if not 1 <= port <= 65535:
        raise ValueError(f"port out of range: {port}")
    return port
