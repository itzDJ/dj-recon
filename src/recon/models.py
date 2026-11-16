from dataclasses import dataclass


@dataclass
class Service:
    port: int
    protocol: str
    name: str
    version: str = ""  # optional field which is why = "" is needed (sets the default in case it's blank)
