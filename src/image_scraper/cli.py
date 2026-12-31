import argparse, json, pathlib
from .core import download_images, extract_images, fetch_bytes, filter_formats, robots_allowed
def main(argv=None):
    ap=argparse.ArgumentParser(prog="image-scraper",description="Bulk image downloader (robots-respecting).")
    ap.add_argument("url"); ap.add_argument("-o","--output",default="images")
    ap.add_argument("--formats",help="comma list e.g. jpg,png,webp"); ap.add_argument("--min-kb",type=int,default=0)
    ap.add_argument("--limit",type=int); ap.add_argument("--delay",type=float,default=0.5)
    ap.add_argument("--list",action="store_true",help="list image URLs only"); ap.add_argument("--ignore-robots",action="store_true")
    a=ap.parse_args(argv)
    if not a.ignore_robots and not robots_allowed(a.url): raise SystemExit(f"robots.txt disallows scraping {a.url}")
    html=fetch_bytes(a.url).decode("utf-8",errors="replace")
    urls=filter_formats(extract_images(html,a.url),a.formats.split(",") if a.formats else None)
    if a.list:
        print("\n".join(urls[:a.limit])); return 0
    m=download_images(urls,a.output,min_kb=a.min_kb,limit=a.limit,delay=a.delay)
    print(json.dumps({"found":len(urls),"saved":sum(1 for x in m if "file" in x),"dir":a.output},indent=2)); return 0
if __name__=="__main__": raise SystemExit(main())
