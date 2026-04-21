from ingestion_manager import validate_files
from preprocessing_engine import preprocess_files
from transformation_engine import build_curated_and_semantic
from retention_manager import archive_file


def run_pipeline():

    # Step 1: Validate files
    files = validate_files()
    print("Valid files:", files)

    #  Safety check
    if not files:
        print("No valid files found. Pipeline stopped.")
        return

    # Step 2: Preprocess (CSV → Parquet)
    processed_files = preprocess_files(files)
    print("Processed Files:", processed_files)

    # Step 3: Transformation (Curated + Semantic)
    build_curated_and_semantic()

    # Step 4: Archive original CSV files
    for file in files:
        archive_file(file)


if __name__ == "__main__":
    run_pipeline()
