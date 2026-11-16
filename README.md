# dj-recon

Command-line tool that scans a networked device for open services and hidden web content, then highlights the findings most worth investigating.

## Usage

```
sudo recon 10.10.10.10
sudo recon 10.10.10.10:8080
sudo recon example.com
```

NOTE: sudo allows nmap to inherit root for faster and more accurate scanning

## What it does

Chains nmap and httpx, crawls the site itself, and feeds ffuf (grabbing wordlists if they're missing). Pulls everything into one format and ranks what's worth a look.

## Roadmap

### Primary

- [x] Project setup (uv)
- [x] Target parsing (ip / ip:port / host)
- [x] External tool runner (skip + warn if one's missing)
- [x] nmap (port scan + versions)
- [ ] Optional --vuln flag (nmap vuln scripts)
- [ ] One internal format for all results (hosts, services, pages, findings)
- [ ] httpx (web probe: status, title, web server + tech stack, redirects)
- [ ] Crawler (follow same-site links to map pages, forms, scripts, comments)
- [ ] ffuf (dir discovery)
- [ ] Find or fetch wordlists
- [ ] Colored output, saved to a file per run
- [ ] Ranking rules
- [ ] Chain stages together

### Possible TODOs

- [ ] Unit tests
- [ ] Replace httpx and ffuf with my own code (fewer external tools; nmap stays)
- [ ] Subdomain enumeration (find other subdomains of a hostname target)
- [ ] Sudo detection / no sudo fallback (warn + add -Pn when run without root)
