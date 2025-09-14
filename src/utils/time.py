import re
from datetime import datetime, timezone, timedelta

def standardize_date(date: str):
  m = re.search(r"(\d{1,2})[\/\-](\d{1,2})[\/\-](\d{4}).*?(\d{1,2}):(\d{2})", date)
  if not m:
      return None
  day, month, year, hour, minute = m.groups()
  return f"{int(day):02d}/{int(month):02d}/{year} {int(hour):02d}:{int(minute):02d}"

def date_to_timestamp(date: str):
  dt_str = standardize_date(date)
  if dt_str is None:
    return None
  
  dt = datetime.strptime(dt_str, "%d/%m/%Y %H:%M")
  dt = dt.replace(tzinfo=timezone(timedelta(hours=7)))
  return int(dt.timestamp())

def format_timestamp(ts: int):
  dt = datetime.fromtimestamp(ts, tz=timezone(timedelta(hours=7)))
  return dt.strftime("%d%m%Y")

def get_start_date_ts(date_str: str):
  # Parse input date string (DD/MM/YYYY)
  dt = datetime.strptime(date_str, "%d/%m/%Y")
  tz = timezone(timedelta(hours=7))
  start_dt = dt.replace(hour=0, minute=0, second=0, microsecond=0, tzinfo=tz)
  return int(start_dt.timestamp())

def get_end_date_ts(date_str: str):
  # Parse input date string (DD/MM/YYYY)
  dt = datetime.strptime(date_str, "%d/%m/%Y")
  tz = timezone(timedelta(hours=7))
  end_dt = dt.replace(hour=23, minute=59, second=59, microsecond=0, tzinfo=tz)
  return int(end_dt.timestamp())
  
  
def get_prev_week_date(date_str: str):
  dt = datetime.strptime(date_str, "%d/%m/%Y")
  prev_week_dt = dt - timedelta(days=7)
  return prev_week_dt.strftime("%d/%m/%Y")

def get_yesterday_date(date_str: str):
  dt = datetime.strptime(date_str, "%d/%m/%Y")
  yesterday_dt = dt - timedelta(days=1)
  return yesterday_dt.strftime("%d/%m/%Y")