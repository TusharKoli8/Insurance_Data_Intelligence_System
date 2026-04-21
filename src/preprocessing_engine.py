import pandas as pd
import os
from datetime import datetime

PREPROCESSED_PATH = "../data/preprocessed"


def preprocess_files(valid_files):

    processed_files = []

    for file in valid_files:

        df = pd.read_csv(file)

        # remove duplicates
        df = df.drop_duplicates()

        # ingestion date
        df["ingestion_date"] = datetime.now().date()

        # file date from filename
        file_name = os.path.basename(file)
        file_date = file_name.split("_")[1].split(".")[0]

        df["file_date"] = file_date

        # convert to parquet
        parquet_name = file_name.replace(".csv", ".parquet")
        output_path = os.path.join(PREPROCESSED_PATH, parquet_name)

        df.to_parquet(output_path, index=False)

        print(f"{parquet_name} loaded to preprocessed layer")

        processed_files.append(output_path)

    return processed_files
