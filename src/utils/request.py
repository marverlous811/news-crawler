import requests
from bs4 import BeautifulSoup, NavigableString, Tag

def get_content_from_site(url: str, headers: dict = None):
  response = requests.get(url,headers=headers)
  return BeautifulSoup(response.content, 'html.parser')

def get_text_from_tag(tag: BeautifulSoup):
  res = ""
  if isinstance(tag, NavigableString):
    return tag.get_text(strip=True)
  elif isinstance(tag, Tag):
    if tag.contents.__len__() > 1:
      for content in tag.contents:
        res += get_text_from_tag(content) + " "
      return res.strip()
    else:
      return tag.get_text(strip=True)
    
  