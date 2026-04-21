import os
import pandas as pd

PREPROCESSED_PATH = "../data/preprocessed"


def get_latest_file(prefix):
    files = os.listdir(PREPROCESSED_PATH)
    filtered = [f for f in files if f.startswith(prefix)]

    if not filtered:
        raise Exception(f"No file found for {prefix}")

    return os.path.join(PREPROCESSED_PATH, sorted(filtered)[-1])


def build_curated_and_semantic():

    # Get latest files
    claims_file = get_latest_file("claims")
    policies_file = get_latest_file("policies")
    customers_file = get_latest_file("customers")

    # Extract date from file
    from datetime import datetime

    file_date = datetime.now().strftime("%Y%m%d")

    # Load data
    claims = pd.read_parquet(claims_file)
    policies = pd.read_parquet(policies_file)
    customers = pd.read_parquet(customers_file)

    # Normalize columns
    claims.columns = claims.columns.str.lower().str.strip()
    policies.columns = policies.columns.str.lower().str.strip()
    customers.columns = customers.columns.str.lower().str.strip()

    # Merge
    claims_enriched = claims.merge(policies, on="policy_id", how="left")
    claims_enriched = claims_enriched.merge(customers, on="customer_id", how="left")

    # Create folders
    os.makedirs("../data/curated", exist_ok=True)
    os.makedirs("../data/semantic", exist_ok=True)

    # Save curated
    curated_path = f"../data/curated/claims_enriched_{file_date}.parquet"
    claims_enriched.to_parquet(curated_path, index=False)
    print(f"{curated_path} created")

    # Semantic 1
    policies_claim = (
        claims_enriched.groupby("policy_id")["claim_amount"]
        .sum()
        .reset_index()
    )

    policy_path = f"../data/semantic/Policies_Total_ClaimAmt_{file_date}.parquet"
    policies_claim.to_parquet(policy_path, index=False)
    print(f"{policy_path} created")

    # Semantic 2
    cities_claim = (
        claims_enriched.groupby("city")["claim_amount"]
        .sum()
        .reset_index()
    )

    city_path = f"../data/semantic/Cities_Total_ClaimAmt_{file_date}.parquet"
    cities_claim.to_parquet(city_path, index=False)
    print(f"{city_path} created")
