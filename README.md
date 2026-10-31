# dj-recon

Command-line tool that scans a networked device for open services and hidden web content, then highlights the findings most worth investigating.

## Usage

```
recon 10.10.10.10
recon 10.10.10.10:8080
recon example.com
```

Options:

- `-w, --wordlist PATH` — wordlist for directory discovery (also skips the SecLists lookup/download)
- `--vuln` — add nmap's vuln scripts
- `-h, --help` — full usage options and info

## What it does

Chains nmap and httpx, crawls the site itself, and feeds ffuf (grabbing wordlists if they're missing). Pulls everything into one format and ranks what's worth a look.

## Roadmap

### Primary

- [x] Project setup (uv)
- [x] Target parsing (ip / ip:port / host)
- [x] External tool runner (skip + warn if one's missing)
- [ ] nmap (port scan + versions)
- [ ] One internal format for all results (hosts, services, pages, findings)
- [ ] httpx (web probe: status, title, web server + tech stack, redirects)
- [ ] Crawler (follow same-site links to map pages, forms, scripts, comments)
- [ ] ffuf (dir discovery)
- [ ] Find or fetch wordlists
- [ ] Colored output, saved to a file per run
- [ ] Ranking rules
- [ ] Chain stages together

### Possible TODOs

- Replace httpx and ffuf with my own code (fewer external tools; nmap stays)
- Subdomain enumeration (find other subdomains of a hostname target)
