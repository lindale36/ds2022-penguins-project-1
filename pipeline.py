import pandas as pd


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


def main():
    data = extract("data/penguins.csv")
    summary = transform(data)
    load(summary, "output/summary.csv")


if __name__ == "__main__":
    main()

