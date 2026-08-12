from urllib.request import urlopen
from bs4 import BeautifulSoup

from urllib.error import HTTPError
from urllib.error import URLError

def get_color(url):
    try:
        html = urlopen(url).read()
        soup = BeautifulSoup(html, "html.parser")

        green_list = soup.findAll("span", {"class": "green"})
        red_list = soup.findAll("span", {"class": "red"})


        """Finding the red text"""
        print("==========RED==========")
        for name in red_list:
            print(name.get_text())
        print("=======================")

        """Finding the green text"""
        print("==========GREEN==========")
        for name in green_list:
            print(name.get_text())
        print("=======================")
    except (HTTPError, URLError) as e:
        print("SOMETHING IS WRONG: ", e)
    else:
        print("OK")


get_color("https://www.pythonscraping.com/pages/warandpeace.html")