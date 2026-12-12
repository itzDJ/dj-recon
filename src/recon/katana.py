from urllib.parse import urlparse

from recon.runner import run


def crawl(url):
    """crawl the site with katana and return the urls it finds on that host"""
    # fmt: off
    output = run(
        [
            "katana",
            "-list", url,
            "-headless",  # load pages in Chrome so JS apps work
            "-js-crawl",  # pull endpoints out of .js files
            "-known-files", "all",  # also check robots.txt and sitemap.xml
            "-field-scope", "fqdn",  # stay on this exact hostname
            "-crawl-duration", "2m",  # stop after 2 minutes max
            "-extension-filter",  # skip images, fonts, and css
            "png,jpg,jpeg,gif,svg,ico,avif,webp,css,woff,woff2,ttf",
            "-silent",
            "-no-color",
            "-disable-update-check",
        ]
    )
    # fmt: on
    if not output:
        return []

    host = urlparse(url).netloc
    # using set comprehension below instead of a list to drop duplicates
    urls = {line for line in output.splitlines() if urlparse(line).netloc == host}
    # drop template placeholders like {{href}} that katana pulls out of JS
    urls = {url for url in urls if "%7B" not in url}
    return sorted(urls)
