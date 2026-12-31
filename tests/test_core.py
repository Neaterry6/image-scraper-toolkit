import tempfile, unittest, pathlib
from image_scraper.core import download_images, extract_images, filter_formats
HTML='<img src="/a.jpg" srcset="/b.png 2x, /a.jpg 1x"><meta property="og:image" content="https://cdn.ex.com/c.webp">'
class T(unittest.TestCase):
    def test_extract(self):
        self.assertEqual(extract_images(HTML,"https://ex.com/p"),["https://ex.com/a.jpg","https://ex.com/b.png","https://cdn.ex.com/c.webp"])
    def test_sitemap(self):
        xml="<urlset><url><image:loc>https://ex.com/x.jpg</image:loc></url></urlset>"
        self.assertEqual(extract_images(xml),["https://ex.com/x.jpg"])
    def test_filter_dedupe(self):
        self.assertEqual(filter_formats(["https://e/a.jpg","https://e/b.gif"],["jpg"]),["https://e/a.jpg"])
        with tempfile.TemporaryDirectory() as d:
            m=download_images(["https://e/a.jpg","https://e/b.jpg"],d,delay=0,fetch=lambda u:b"same-bytes")
            self.assertEqual(len([x for x in m if "file" in x]),1)
            self.assertTrue((pathlib.Path(d)/"manifest.json").exists())
if __name__=="__main__": unittest.main()
