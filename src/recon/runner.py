import shutil
import subprocess
import sys


# NOTE: type hint used on run function since the definition feature in neovim's lsp wasn't working in other files
def run(args) -> str | None:
    """run an external tool, return its output (or None if it isn't installed)

    args is the command as a list of strings. e.g., ["nmap", "-p-", "10.10.10.10"]
    """
    tool = args[0]
    if shutil.which(tool) is None:
        print(f"warning: {tool} not found, skipping", file=sys.stderr)
        return None
    return subprocess.run(
        args, stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False
    ).stdout
