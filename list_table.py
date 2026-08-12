from urllib.request import urlopen
from bs4 import BeautifulSoup
from urllib.error import URLError, HTTPError


def list_table(url):
    html = urlopen(url).read()
    soup = BeautifulSoup(html, "html.parser")

    for child in soup.select('table'):

