from urllib.request import urlopen
from bs4 import BeautifulSoup

from urllib.error import URLError
from urllib.error import HTTPError

def get_title(url):
    try:
        html = urlopen(url)
        bs = BeautifulSoup(html, "html.parser")
        print(bs.find_all("title"))
    except URLError as e:
        print("URLERROR: ", e)
    except HTTPError as e:
        print("HTTPERROR: ", e)
    else:
        print("OK")

get_title("http://www.pythonscraping.com/pages/page1.html")