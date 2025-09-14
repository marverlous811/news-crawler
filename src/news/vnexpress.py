from src.utils.request import get_content_from_site, get_text_from_tag
from src.utils.time import date_to_timestamp
from src.news.common import News, NewsAdapter

class VnexpressAdapter(NewsAdapter):
  def get_news_from_page(self, category: str, page: int):
    endpoint = endpoint_builder(category, page)
    content = get_content_from_site(endpoint)
    list_news = content.find_all("article", class_="item-news")
    list_link = []
    for news in list_news:
      link = news.find("a")
      if link is None:
        continue
      artile_data = {
        "link": link.get("href"),
        "title": link.get("title")
      }
      list_link.append(artile_data)
    return list_link

  def load_content_news_from_page(self, path: str):
    content = get_content_from_site(path)
    header = content.find("div", class_="header-content")
    date = header.find("span", class_="date").get_text(strip=True)
    ts = date_to_timestamp(date)
    title = content.find("h1", class_="title-detail").get_text(strip=True)
    description = get_text_from_tag(content.find("p", class_="description"))

    paragraphs = content.find_all("p", class_="Normal")
    paragraphs_content = ""
    for p in paragraphs:
      paragraphs_content += p.get_text(strip=True) + " "

    obj = {
      "date": date,
      "ts": ts,
      "title": title,
      "description": description,
      "paragraphs": paragraphs_content
    }

    return News.from_json(obj)

  def name(self) -> str:
    return "vnexpress"
  

def endpoint_builder(category: str, page: int):
  if page == 1:
    return f"https://vnexpress.net/{category}"
  else:
    return f"https://vnexpress.net/{category}-p{page}"
