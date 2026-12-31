# 🖼️ Image Scraper Toolkit

[![CI](https://github.com/Neaterry6/image-scraper-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/Neaterry6/image-scraper-toolkit/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Bulk-download images from a page or sitemap — size/format filters, hash dedupe, robots.txt respected.

Part of the open-source toolkit by [Neaterry6](https://github.com/Neaterry6) — see the profile for the full suite (scrapers, builders, security, screenshot and media tools).

## ✨ Features

- Collects `<img src>`, `srcset`, Open Graph images and sitemap `<image:loc>` entries
- Filter by format (`--formats jpg,png,webp`) and minimum size (`--min-kb`)
- SHA-256 dedupe — identical images saved once
- JSON manifest of everything downloaded (url, file, bytes, hash)
- robots.txt respected by default, polite delay, `--limit` cap
- Dry-run listing without downloading (`--list`)

## 📦 Install

Requires Python 3.10+.

```bash
pip install git+https://github.com/Neaterry6/image-scraper-toolkit
```

Or from a clone (editable, for development):

```bash
git clone https://github.com/Neaterry6/image-scraper-toolkit
cd image-scraper-toolkit
pip install -e .
```

## 🚀 Usage

```bash
image-scraper https://example.com/gallery -o ./images
image-scraper https://example.com/sitemap.xml --formats jpg,webp --min-kb 50 --limit 100
image-scraper https://example.com/page --list
```

Run `image-scraper --help` for every option.

## ⚖️ Responsible use

Only use this tool on sites, media, devices and files you own or have explicit permission to work with. No DRM, paywall or access-control bypass. See [SECURITY.md](SECURITY.md).

## 🛠️ Development

```bash
pip install -e .
python -m unittest discover -s tests -v
```

## 📄 License

MIT © Akewushola Abdulbakri Temitope ([Neaterry6](https://github.com/Neaterry6)) — see [LICENSE](LICENSE).
