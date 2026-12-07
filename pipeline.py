import os
import time

import pandas as pd
from pymongo import MongoClient


def extract(input_path):
    """Read penguin data from a CSV file."""
    return pd.read_csv(input_path)


def transform(data):
    """Clean penguin data and summarize average body mass."""
    data = data.dropna(subset=["body_mass_g"]).copy()

    data["body_mass_kg"] = data["body_mass_g"] / 1000

    summary = data.groupby(
        ["species", "island"], as_index=False
    )["body_mass_kg"].mean()

    return summary


def load(data, output_path):
    """Save the transformed data to a CSV file."""
    data.to_csv(output_path, index=False)


def load_mongodb(data, uri):
    """Save the transformed data to MongoDB Atlas."""
    with MongoClient(uri, serverSelectionTimeoutMS=10000) as client:
        database = client["penguins_etl"]
        collection = database["summary"]

        records = data.to_dict("records")

        for record in records:
            collection.update_one(
                {
                    "species": record["species"],
                    "island": record["island"]
                },
                {"$set": record},
                upsert=True
            )

        print(f"MongoDB records saved: {len(records)}")


def main():
    start_time = time.perf_counter()

    data = extract("data/penguins.csv")

    records_read = len(data)
    records_rejected = data["body_mass_g"].isna().sum()

    summary = transform(data)
    load(summary, "output/summary.csv")

    mongodb_uri = os.getenv("MONGODB_URI")

    if mongodb_uri:
        load_mongodb(summary, mongodb_uri)
    else:
        print("MongoDB loading skipped: no URI configured.")

    records_written = len(summary)
    elapsed_time = time.perf_counter() - start_time

    print("ETL Run Metrics")
    print(f"Records read: {records_read}")
    print(f"Records rejected: {records_rejected}")
    print(f"Records written: {records_written}")
    print(f"Elapsed time: {elapsed_time:.4f} seconds")


if __name__ == "__main__":
    main()

