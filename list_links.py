#web crawlers
from bs4 import BeautifulSoup
from urllib.request import urlopen
from urllib.error import URLError, HTTPError


def list_links(url):
    try:
        html = urlopen(url).read()
        soup = BeautifulSoup(html, "html.parser")
        for link in soup.find_all('a'):
            if 'href' in link.attrs:
                print(link.attr('href'))
    except URLError as e:
        print("SOMETHING WENT WRONG: ", e)

list_links("https://en.wikipedia.org/wiki/Kevin_Bacon")