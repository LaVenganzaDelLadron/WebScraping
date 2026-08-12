import re
from urllib.request import urlopen
from bs4 import BeautifulSoup

from urllib.error import URLError, HTTPError


def get_specific_text(url):
    html = urlopen(url).read()
    soup = BeautifulSoup(html, "html.parser")

    for u in soup.select('Well'):
        txt = ' '.join(' '.join(u.get_text(strip=True).split('"')).strip().split(':')[0].split()[3:-1])
        print(txt)


get_specific_text("https://www.pythonscraping.com/pages/warandpeace.html")
