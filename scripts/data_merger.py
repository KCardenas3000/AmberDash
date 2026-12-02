import glob
import os
import pandas as pd

all_csv_files = glob.glob("raw_senate_data/*.csv")
print(f"Found {len(all_csv_files)} state CSV files to merge.")

master_df = pd.concat((pd.read_csv(f) for f in all_csv_files), ignore_index=True)

master_df["recipient_clean"] = (
    master_df["recipient_name"]
    .str.upper()
    .str.strip()
    .str.replace(r"\s+(LLC|INC|CORP|LTD|GROUP)\.?$", "", regex=True)
)

os.makedirs("data", exist_ok=True)
output_file = "data/merged_battleground_senate_data.csv"
master_df.to_csv(output_file, index=False)

print(
    f"It works! Merged data saved to {output_file}. Total records:"
    f" {len(master_df)}"
)
print(f"File saved to: {output_file}")
