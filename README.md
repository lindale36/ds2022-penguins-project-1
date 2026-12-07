
# Palmer Penguins ETL Pipeline

## Purpose

This project builds a containerized ETL pipeline using the Palmer Penguins dataset. The pipeline calculates the average body mass in kilograms by penguin species and island.

## Data Source

The Palmer Penguins dataset contains 344 penguin records, including species, island, and body measurements.

Dataset: https://allisonhorst.github.io/palmerpenguins/

The fixed input dataset is stored in `data/penguins.csv`.

## ETL Pipeline

### Extract

Read penguin records from the input CSV file.

### Transform

- Remove records with missing body mass measurements.
- Convert body mass from grams to kilograms.
- Calculate average body mass by species and island.

### Load

Save the transformed data to `output/summary.csv`.

## Architecture

![ETL Architecture](assets/architecture.svg)

## Required Configuration

Docker must be installed and running.

The application dependencies are declared in `requirements.txt` and installed inside the Docker container.

No API keys or environment variables are required.

Run the following commands from the project root directory.

## Build

```bash
docker build -t penguins-etl .
```

## Run

```bash
mkdir -p output

docker run --rm \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/output:/app/output" \
  penguins-etl
```

## Automated Tests

```bash
docker run --rm penguins-etl python -m unittest discover -s tests -v
```

The five automated test cases verify:

- Extraction
- Transformation
- Missing data
- Loading
- Complete pipeline

## Expected Output

The transformed data is saved in `output/summary.csv`.

The output contains the following columns:

- species
- island
- body_mass_kg

The body_mass_kg column represents the average body mass in kilograms for each species and island combination.

The output directory is mounted from the host, so the saved CSV remains available after the container exits.

## Credits

Data: Palmer Penguins, Allison Horst, Alison Hill, and Kristen Gorman.

Dataset license: CC0.

Project structure and transformation approach: DS 2022 Data Project 1 assignment and worked example.

Python implementation developed with assistance from ChatGPT.

## License

See the LICENSE file for the project code license.


