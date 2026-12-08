from dataclasses import dataclass, field


@dataclass
class Service:
    port: int
    protocol: str
    name: str
    version: str = ""  # optional field which is why = "" is needed (sets the default in case it's blank)


@dataclass
class Web:
    """
    a web port httpx found

    - server is the software the site says it runs (Apache)
    - tech is the software httpx detects (Apache, Ubuntu)
    """

    url: str
    status: int
    title: str = ""
    server: str = ""
    tech: list[str] = field(default_factory=list)  # dataclasses don't allow = []


@dataclass
class FoundPath:
    """a path ffuf found"""

    url: str
    status: int
    size: int
    redirect: str = ""
