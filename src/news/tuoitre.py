from src.news.common import News, NewsAdapter
from src.utils.request import get_content_from_site, get_text_from_tag
from src.utils.time import date_to_timestamp


def category_to_id(category: str):
  match category:
    case "phap-luat":
      return 6
    case _:
      return 1

class TuoitreAdapter(NewsAdapter):
  def get_news_from_page(self, category: str, page: int):
    category_id = category_to_id(category)
    # https://tuoitre.vn/timeline/6/trang-2.htm
    endpoint = f"https://tuoitre.vn/timeline/{category_id}/trang-{page}.htm"
    # print(endpoint)
    content = get_content_from_site(endpoint)
    # print(content)
    list_news = content.find_all("div", class_="box-category-item")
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
    try:
      endpoint = f"https://tuoitre.vn{path}"
      content = get_content_from_site(endpoint)
      date_div = content.find("div", class_="detail-time")
      date = date_div.find("div").get_text(strip=True)
      ts = date_to_timestamp(date)
      title = content.find("h1", class_="detail-title").get_text(strip=True)
      description = get_text_from_tag(content.find("h2", class_="detail-sapo"))

      detail = content.find("div", class_="detail-content")
      paragraphs = detail.find_all("p")
      paragraphs_content = ""
      for p in paragraphs:
        paragraphs_content += get_text_from_tag(p) + " "

      obj = {
        "date": date,
        "ts": ts,
        "title": title,
        "description": description,
        "paragraphs": paragraphs_content
      }

      return News.from_json(obj)
    except Exception as e:
      print(e)
      traceback.print_exc()
      return None
    
  def name(self) -> str:
    return "tuoitre"