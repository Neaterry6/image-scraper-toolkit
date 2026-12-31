import hashlib, json, re, time, urllib.request, urllib.robotparser
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse
class _P(HTMLParser):
    def __init__(self):
        super().__init__(); self.imgs=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="img":
            if a.get("src"): self.imgs.append(a["src"])
            for part in (a.get("srcset") or "").split(","):
                u=part.strip().split(" ")[0]
                if u: self.imgs.append(u)
        if tag=="meta" and a.get("property")=="og:image" and a.get("content"): self.imgs.append(a["content"])
def extract_images(html,base_url=""):
    """Image URLs from HTML or sitemap XML, de-duplicated, order preserved."""
    urls=[]
    if "<urlset" in html or "<image:loc>" in html:
        urls=re.findall(r"<image:loc>\s*([^<]+?)\s*</image:loc>",html)
        if not urls: urls=re.findall(r"<loc>\s*([^<]+?\.(?:jpe?g|png|webp|gif|avif))\s*</loc>",html,re.I)
    else:
        p=_P(); p.feed(html); urls=p.imgs
    out=[]
    for u in urls:
        u=urljoin(base_url,u.strip())
        if u.startswith(("http://","https://")) and u not in out: out.append(u)
    return out
def filter_formats(urls,formats=None):
    if not formats: return list(urls)
    exts=tuple("."+f.lower().lstrip(".") for f in formats)
    return [u for u in urls if urlparse(u).path.lower().endswith(exts)]
def robots_allowed(url,user_agent="image-scraper-toolkit"):
    u=urlparse(url); rp=urllib.robotparser.RobotFileParser(); rp.set_url(f"{u.scheme}://{u.netloc}/robots.txt")
    try: rp.read()
    except Exception: return True
    return rp.can_fetch(user_agent,url)
def fetch_bytes(url,timeout=30):
    req=urllib.request.Request(url,headers={"User-Agent":"image-scraper-toolkit/0.1 (+polite scraper)"})
    with urllib.request.urlopen(req,timeout=timeout) as r: return r.read()
def download_images(urls,out_dir,min_kb=0,limit=None,delay=0.5,fetch=fetch_bytes):
    """Download with hash dedupe + min-size filter. Returns manifest list."""
    import pathlib
    d=pathlib.Path(out_dir); d.mkdir(parents=True,exist_ok=True)
    seen=set(); manifest=[]
    for u in urls[:limit]:
        if delay: time.sleep(delay)
        try: data=fetch(u)
        except Exception as e: manifest.append({"url":u,"error":str(e)}); continue
        if len(data)<min_kb*1024: continue
        h=hashlib.sha256(data).hexdigest()
        if h in seen: continue
        seen.add(h)
        name=pathlib.Path(urlparse(u).path).name or f"{h[:12]}.jpg"
        if (d/name).exists(): name=f"{h[:8]}-{name}"
        (d/name).write_bytes(data)
        manifest.append({"url":u,"file":name,"bytes":len(data),"sha256":h})
    (d/"manifest.json").write_text(json.dumps(manifest,indent=2))
    return manifest
