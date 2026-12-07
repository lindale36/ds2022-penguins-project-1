# Penguin Data ETL Pipeline

## Project Overview

This project implements a containerized Extract, Transform, and Load (ETL) pipeline using the Palmer Penguins dataset. The pipeline cleans penguin body mass data, converts measurements from grams to kilograms, and calculates average body mass by species and island.

## Data Source

Palmer Penguins Dataset:
https://allisonhorst.github.io/palmerpenguins/

The dataset contains 344 penguin observations.

## ETL Pipeline

### Extract
- Read the penguin dataset from data/penguins.csv using pandas.

### Transform
- Remove records with missing body mass measurements.
- Convert body mass from grams to kilograms.
- Group records by species and island.
- Calculate average body mass for each group.

### Load
- Save the transformed data to output/summary.csv.
- Optionally save the transformed data to MongoDB Atlas.

## Architecture

![ETL Architecture](assets/architecture.svg)

## Requirements

- Docker
- MongoDB Atlas account (optional, for database loading)

## Build the Docker Image

```bash
docker build -t penguins-etl .
```

## Run the Pipeline

```bash
docker run --rm \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/output:/app/output" \
  penguins-etl
```

The input and output directories are mounted as Docker volumes so that the data and generated output persist outside the container.

## Run Automated Tests

```bash
docker run --rm penguins-etl python -m unittest discover -s tests -v
```

The automated tests cover extraction, transformation, missing data handling, loading, and the complete ETL pipeline.

## Output

The pipeline generates output/summary.csv with the following columns:

- species
- island
- body_mass_kg

Each row represents the average body mass in kilograms for a species and island combination.

## Extra Credit Features

### 1. Run Metrics

The pipeline reports useful execution metrics:

- Records read: 344
- Records rejected: 2
- Records written: 5
- Elapsed execution time in seconds

Elapsed time varies between executions.

### 2. GitHub Container Registry

The Docker image is publicly available through GitHub Container Registry with version tag 1.1.0.

Run the published image without building it locally:

```bash
docker run --rm --pull always \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/output:/app/output" \
  ghcr.io/lindale36/penguins-etl:1.1.0
```

### 3. MongoDB Atlas Integration

The pipeline can additionally load the transformed data into MongoDB Atlas.

Database: penguins_etl

Collection: summary

MongoDB loading uses upserts to prevent duplicate records when the pipeline is executed repeatedly.

Database credentials are read from the MONGODB_URI environment variable.

To configure MongoDB, copy the example environment file:

```bash
cp .env.example .env
```

Replace the placeholders in .env with your MongoDB database credentials and cluster hostname. URL-encode special characters in the password if necessary. Configure your MongoDB Atlas network access and database user permissions.

Run the pipeline with MongoDB enabled:

```bash
docker run --rm \
  --env-file .env \
  -v "$(pwd)/data:/app/data" \
  -v "$(pwd)/output:/app/output" \
  ghcr.io/lindale36/penguins-etl:1.1.0
```

The pipeline saves five summarized records to MongoDB in addition to the CSV output.

MongoDB loading is optional. If MONGODB_URI is not configured, the pipeline still generates the CSV output.

The .env file is excluded from version control to protect database credentials.

## Credits

- Palmer Penguins dataset: Allison Horst, Alison Hill, and Kristen Gorman.
- Dataset license: CC0.
- DS2022 course materials and worked examples.
- ChatGPT: assistance with implementation, debugging, and documentation.

## License

This project is licensed under the MIT License. See LICENSE for details.

