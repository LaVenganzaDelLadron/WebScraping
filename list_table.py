from urllib.request import urlopen
from bs4 import BeautifulSoup
from urllib.error import URLError, HTTPError


def list_table(url):
    html = urlopen(url).read()
    soup = BeautifulSoup(html, "html.parser")

    table = soup.find('table',{'id':'giftList'})

    if table is not None:
        for child in table.children:
            print(child.get_text())
    else:
        print("No table")


list_table("http://www.pythonscraping.com/pages/page3.html")
