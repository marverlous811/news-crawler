#!/usr/bin/python
# -*- coding: utf-8 -*-

from src.news import run_crawler
from src.utils.time import get_prev_week_date, get_start_date_ts, get_end_date_ts, get_yesterday_date
from src.utils.data import merge_csv


whitelist = []


if __name__ == "__main__":
  # run_crawler("vnexpress", "phap-luat", keywords, "01/12/2024", "31/12/2024", "./data")
  # current = "31/12/2024"
  # end = "01/12/2024"
  # page = 219
  # idx = 1

  # while get_start_date_ts(current) >= get_start_date_ts(end):
  #   prev = get_prev_week_date(current)
  #   print(f"Processing {prev} to {current} {page} start with {idx}")
  #   cfg = {
  #     "whitelist": whitelist,
  #     "backlist": [],
  #     "start_date": get_start_date_ts(prev),
  #     "end_date": get_end_date_ts(current),
  #     "directory": "./data",
  #     "start_page": page,
  #     "start_idx": idx,
  #     "category": "phap-luat"
  #   }
  #   page, idx = run_crawler("tuoitre", cfg)
  #   current = get_yesterday_date(prev)
  #   print("====================================================")
    
  merge_csv("./data", "tuoitre-30112024-31122024.csv")

  # run_crawler("vnexpress", "phap-luat", keywords, "01/01/2024", "31/12/2024", "./data")
  # run_crawler("tuoitre", "phap-luat", keywords, "01/01/2024", "31/12/2024", "./data")