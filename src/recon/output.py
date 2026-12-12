RED = "\033[31m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
NORMAL = "\033[0m"  # switches back to the terminal's normal color

BANNER = r"""
     _  _                                
  __| |(_)      _ __ ___  ___ ___  _ __  
 / _` || |_____| '__/ _ \/ __/ _ \| '_ \ 
| (_| || |_____| | |  __/ (_| (_) | | | |
 \__,_|/ |     |_|  \___|\___\___/|_| |_|
     |__/
"""

HIGH = [
    ".git/",  # .git/HEAD, .git/config (not .gitignore)
    ".env",
    ".bak",
    ".sql",
    ".zip",
    "backup",
    "passwd",
    "phpinfo",
    "phpmyadmin",
    "telnet",
]
MEDIUM = [
    "admin",
    "login",
    "upload",
    "config",
    "/api",
    "ftp",
    "mysql",
    "redis",
    "tomcat",
]


def tee(line, log):
    """
    print a line and save it to the log file

    named after the unix "tee" command
    """
    print(line)
    print(line, file=log)


def print_banner(log):
    """print the title and the color legend"""
    tee(f"{BLUE}{BANNER}{NORMAL}", log)
    tee(
        f"\n{RED}red{NORMAL} = high severity   {YELLOW}yellow{NORMAL} = medium severity",
        log,
    )


def print_header(title, log):
    """print a section title"""
    tee(f"\n{BLUE}== {title} =={NORMAL}", log)


def print_result(line, log):
    """print and save a result (red or yellow based on severity)"""
    if any(word in line.lower() for word in HIGH):
        line = f"{RED}{line}{NORMAL}"
    elif any(word in line.lower() for word in MEDIUM):
        line = f"{YELLOW}{line}{NORMAL}"
    tee(line, log)
