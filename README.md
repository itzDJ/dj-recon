# dj-recon

Command-line tool that scans a networked device for open services and hidden web content, then highlights the findings most worth investigating.

## Usage

```
uv run recon 10.10.10.10
uv run recon 10.10.10.10:8080
uv run recon example.com
```

Optionally use sudo for faster and more accurate nmap scans

## Requirements

- [uv](https://docs.astral.sh/uv/)
- [nmap](https://nmap.org/)
- [httpx](https://github.com/projectdiscovery/httpx)
- [ffuf](https://github.com/ffuf/ffuf)

Missing tools are skipped with a warning.

Tested on macOS; should work on Linux with the required tools installed.

## What it does

Chains nmap and httpx, crawls the site itself, and feeds ffuf (grabbing wordlists if they're missing). Pulls everything into one format and ranks what's worth a look.

## Roadmap

### Primary

- [x] Project setup (uv)
- [x] Target parsing (ip / ip:port / host)
- [x] External tool runner (skip + warn if one's missing)
- [x] nmap (port scan + versions)
- [x] Shared data model for results (grows per stage)
- [x] httpx (web probe: status, title, web server + tech stack)
- [ ] Crawler (follow same-site links to map pages, forms, scripts, comments)
- [ ] Find or fetch wordlists
- [ ] ffuf (dir discovery)
- [ ] Colored output, saved to a file per run
- [ ] Optional --vuln flag (nmap vuln scripts)
- [ ] Ranking rules
- [ ] Check each tool runs cleanly into the next

### Possible TODOs

- [ ] Unit tests
- [ ] Replace httpx and ffuf with my own code (fewer external tools; nmap stays)
- [ ] Subdomain enumeration (find other subdomains of a hostname target)
- [ ] Sudo detection / no sudo fallback (warn + add -Pn when run without root)
