from pathlib import Path
import pandas as pd

def preprocess_data(pr_folder, ghi_folder, output_file="processed_data.csv"):
    """Load PR and GHI CSV files, merge them, and save the processed dataset."""

    def load_folder(folder):
        dfs = [pd.read_csv(file) for file in Path(folder).rglob("*.csv")]

        if not dfs:
            raise ValueError(f"No CSV files found in {folder}")

        return pd.concat(dfs, ignore_index=True)

    # Load datasets
    pr = load_folder(pr_folder)
    ghi = load_folder(ghi_folder)

    # Merge on Date
    merged = pd.merge(pr, ghi, on="Date")

    # required columns
    merged = merged[["Date", "GHI", "PR"]]

    # processed data
    merged.to_csv(output_file, index=False)

    return merged


processed_df = preprocess_data("data/PR", "data/GHI")

print(processed_df.head())
print("Total Number Of Rows:", len(processed_df))