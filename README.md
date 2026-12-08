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
- [katana](https://github.com/projectdiscovery/katana)
- [ffuf](https://github.com/ffuf/ffuf)

Missing tools are skipped with a warning.

Tested on macOS; should work on Linux with the required tools installed.

## What it does

Scans ports (nmap), checks which ones serve web pages (httpx), crawls each site (katana), and finds hidden paths (ffuf, grabbing wordlists if they're missing). Pulls everything into one format and ranks what's worth a look.

## Roadmap

### Primary

- [x] Project setup (uv)
- [x] Target parsing (ip / ip:port / host)
- [x] External tool runner (skip + warn if one's missing)
- [x] Port scan (nmap: open ports + versions)
- [x] Shared data model for results (grows per stage)
- [x] Web probe (httpx: status, title, web server + tech stack)
- [x] Crawler (katana: same-site pages, JS endpoints, robots.txt, sitemap.xml)
- [x] Find or fetch wordlists
- [x] Dir discovery (ffuf)
- [ ] Ranking rules
- [ ] Colored output, saved to a file per run
- [ ] Check each tool runs cleanly into the next

### Possible TODOs

- [ ] Feed crawled paths to ffuf (build an extra wordlist from the site's own URLs + fuzz inside dirs the crawler found)
- [ ] Try .php extensions in ffuf when httpx detects PHP
- [ ] Sudo detection / no sudo fallback (warn + add -Pn when run without root)
- [ ] Optional --vuln flag (nmap: vuln scripts)
- [ ] Subdomain enumeration (find other subdomains of a hostname target)
- [ ] Unit tests
