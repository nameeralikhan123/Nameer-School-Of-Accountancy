# -*- coding: utf-8 -*-
"""Build the GitHub Pages artifact of the PROTECTED site into _site/.

Copies only the files the protected site needs: the loader (index.html), the
encrypted portal (portal.bin), the guest page, the login page, the encrypted
books and the brand files. Plain book PDFs are never published.
It stops if index.html is the readable portal instead of the loader.
"""
import glob, os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "_site")
NEEDED = ["index.html", "portal.bin", "guest.html", "login.html", "manifest.webmanifest",
          "assets/brand/icon-192.png", "assets/brand/icon-512.png",
          "assets/brand/icon-maskable-512.png", "assets/brand/apple-touch-icon.png"]
OPTIONAL = ["robots.txt", "sitemap.xml"]


def main():
    books = sorted(os.path.relpath(p, ROOT).replace("\\", "/") for p in glob.glob(os.path.join(ROOT, "books", "*.bin")))
    fails = ["missing: " + n for n in NEEDED if not os.path.exists(os.path.join(ROOT, n))]
    index = os.path.join(ROOT, "index.html")
    if os.path.exists(index) and os.path.getsize(index) > 1000000:
        fails.append("index.html is the READABLE portal. Upload the index.html of the WEBSITE_UPLOAD folder.")
    if not books:
        fails.append("no encrypted books in books/")
    if fails:
        print("RESULT: FAIL"); [print(" -", f) for f in fails]
        return 1
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    for n in NEEDED + [o for o in OPTIONAL if os.path.exists(os.path.join(ROOT, o))] + books:
        os.makedirs(os.path.dirname(os.path.join(OUT, n)), exist_ok=True)
        shutil.copy2(os.path.join(ROOT, n), os.path.join(OUT, n))
    print("RESULT: PASS - %d books, protected site is in _site" % len(books))
    return 0


if __name__ == "__main__":
    sys.exit(main())
