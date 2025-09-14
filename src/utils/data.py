import os
import pandas as pd

def merge_csv(directory: str, output: str):
  csv_files = [f for f in os.listdir(directory) if f.endswith(".csv")]
  dfs = []
  for file in csv_files:
    file_path = os.path.join(directory, file)
    df = pd.read_csv(file_path)
    dfs.append(df)

  final_df = pd.concat(dfs, ignore_index=True)
  final_df.sort_values(by="id",inplace=True)
  fpath = os.path.join(directory, output)
  final_df.to_csv(fpath, index=False)