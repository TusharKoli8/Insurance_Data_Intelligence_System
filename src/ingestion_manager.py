import os
import json
import pandas as pd

INGESTION_PATH = "C:/devInsureDataPipeline/data/ingestion"
CONTROL_PATH = "../config/control_files"


def validate_files():
    valid_files = []

    for file in os.listdir(INGESTION_PATH):

        if file.endswith(".csv"):

            file_path = os.path.join(INGESTION_PATH, file)

            prefix = file.split("_")[0]

            control_file = f"{prefix}_yyyymmdd.json"
            control_path = os.path.join(CONTROL_PATH, control_file)

            if not os.path.exists(control_path):
                print(f"Control file not found for {file}")
                continue

            # read control json
            with open(control_path, "r") as f:
                control_data = json.load(f)

            expected_extension = control_data["expected_extension"]
            expected_columns = control_data["expected_columns"]
            expected_rows = control_data["expected_rows"]

            # extension check
            if not file.endswith(expected_extension):
                print(f"{file} failed extension validation")
                continue

            # read csv
            df = pd.read_csv(file_path)

            # column validation
            df.columns = df.columns.str.strip().str.lower()
            expected_columns = [col.strip().lower() for col in expected_columns]

            if sorted(df.columns) != sorted(expected_columns):
                print(f"{file} column mismatch")
                continue

            # row count validation
            if len(df) != expected_rows:
                print(f"{file} row count mismatch")
                continue

            print(f"{file} is VALID")
            valid_files.append(file_path)

    return valid_files
