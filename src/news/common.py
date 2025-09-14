from abc import abstractmethod, ABC

class News:
  def __init__(self, title: str, description: str, paragraphs: str, date: str, ts: int):
    self.title = title
    self.description = description
    self.paragraphs = paragraphs
    self.date = date
    self.ts = ts

  def to_json(self):
    return {
      "title": self.title,
      "description": self.description,
      "paragraphs": self.paragraphs,
      "date": self.date,
      "ts": self.ts
    }
  
  def from_json(json: dict):
    return News(json["title"], json["description"], json["paragraphs"], json["date"], json["ts"])

  def is_match_keywords(self, keywords: list[str]):
    text = self.title + " " + self.description + " " + self.paragraphs
    text = text.lower()
    # print(text)
    # print(keywords)
    return any(kw.lower() in text for kw in keywords)

  def __str__(self):
    return f"Title: {self.title}\nDescription: {self.description}\nParagraphs: {self.paragraphs}\nDate: {self.date}\nTS: {self.ts}"

class NewsAdapter(ABC):
  @abstractmethod
  def get_news_from_page(self, category: str, page: int):
    pass
  
  @abstractmethod
  def load_content_news_from_page(self, path: str) -> News:
    pass

  @abstractmethod
  def name() -> str:
    pass
    

