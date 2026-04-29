import sys

import pandas as pd

df =pd.DataFrame({"name":["Alice","Bob","Charlie"], "age":[25,30,35], "city":["New York","Los Angeles","Chicago"]})

print(f"Dataframe \n{df.head()}")

# df.to_json("output.json", index=False)
day = sys.argv[1] if len(sys.argv) > 1 else "0"
df.to_parquet(f"output_data_{day}.parquet")

print("Pipeline completed successfully")