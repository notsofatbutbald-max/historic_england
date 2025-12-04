import csv
import pandas as pd
csv_file='data_files/National_Heritage_List_for_England_NHLE_v02_VIEW_3265974932313317992.csv'
df = pd.read_csv(csv_file)

print(df.to_string())