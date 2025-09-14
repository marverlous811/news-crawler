from time import sleep
import traceback
import pandas as pd
import os

from src.news.common import NewsAdapter
from src.utils.time import format_timestamp, get_start_date_ts, get_end_date_ts
from src.news.vnexpress import VnexpressAdapter
from src.news.tuoitre import TuoitreAdapter

class CrawlerCfg:
  def __init__(self, category: str, keywords: list[str], start_date: int, end_date: int, directory: str):
    if start_date > end_date:
      raise ValueError("start_date must be less than end_date")
    self.category = category
    self.keywords = keywords
    self.start_date = start_date
    self.end_date = end_date
    self.directory = directory
  
  def __str__(self):
    return f"Category: {self.category}\nKeywords: {self.keywords}\nStart Date: {self.start_date}\nEnd Date: {self.end_date}\nDirectory: {self.directory}"

class Crawler:
  adapter: NewsAdapter

  def __init__(self, cfg: CrawlerCfg, adapter: str):
    if adapter == "vnexpress":
      self.adapter = VnexpressAdapter()
    elif adapter == "tuoitre":
      self.adapter = TuoitreAdapter()
    else:
      raise ValueError("Invalid adapter")

    self.df = pd.DataFrame([], columns=["title", "description", "paragraphs", "date"])
    self.cfg = cfg

  def process(self):
    page = 1
    while True:
      try:
        print(f"Processing page {page}...")
        list_link = self.adapter.get_news_from_page(self.cfg.category, page)
        first_news_link = list_link[0]['link']
        first_news = self.adapter.load_content_news_from_page(first_news_link)
        print(f"news_date: {first_news.date} ,new_ts: {first_news.ts}, start_ts: {self.cfg.end_date}, end_ts: {self.cfg.start_date}")
        if first_news.ts > self.cfg.end_date:
          page += 1
          sleep(0.5)
          continue
        if first_news.ts < self.cfg.start_date:
          break

        for link in list_link:
          news = self.adapter.load_content_news_from_page(link['link'])
          if news.ts < self.cfg.start_date:
            break
          if news.is_match_keywords(self.cfg.keywords):
            new_row = pd.DataFrame([{"title": news.title, "description": news.description, "paragraphs": news.paragraphs, "date": news.date}])
            self.df = pd.concat([self.df, new_row])
        
        page += 1
        print(f"Processed page {page}, will sleep...")
        sleep(0.5)
      except Exception as e:
        print(e)
        traceback.print_exc()
        break

  def save_to_csv(self):
    directory = self.cfg.directory
    if not os.path.exists(directory):
      os.makedirs(directory)
    fpath = os.path.join(directory, self.to_fname())
    self.df.to_csv(fpath, index=True)

  def to_fname(self):
    return self.adapter.name() + "-" + str(format_timestamp(self.cfg.start_date)) + "-" + str(format_timestamp(self.cfg.end_date )) + '.csv'

# run crawler
def run_crawler(adapter: str, category: str, keywords: list[str], start_date: str, end_date: str, directory: str):
  start_date_ts = get_start_date_ts(start_date)
  end_date_ts = get_end_date_ts(end_date)
  cfg = CrawlerCfg(category, keywords, start_date_ts, end_date_ts, directory)
  crawler = Crawler(cfg, adapter)
  crawler.process()
  crawler.save_to_csv()
  