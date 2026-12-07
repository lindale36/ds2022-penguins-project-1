import unittest
import tempfile
from pathlib import Path

import pandas as pd

from pipeline import extract, transform, load


class TestPipeline(unittest.TestCase):

    def test_extraction(self):
        """Verify extraction of expected records and fields."""
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "penguins.csv"

            input_path.write_text(
                "species,island,body_mass_g\n"
                "Adelie,Torgersen,3750\n"
                "Adelie,Torgersen,3800\n"
            )

            data = extract(input_path)

            assert len(data) == 2
            assert list(data.columns) == [
                "species", "island", "body_mass_g"
            ]
            assert data.iloc[0]["body_mass_g"] == 3750

    def test_transformation(self):
        """Verify conversion to kilograms and grouped averages."""
        data = pd.DataFrame({
            "species": ["Adelie", "Adelie", "Gentoo"],
            "island": ["Torgersen", "Torgersen", "Biscoe"],
            "body_mass_g": [3000, 4000, 5000]
        })

        result = transform(data)

        assert len(result) == 2
        assert result.iloc[0]["body_mass_kg"] == 3.5
        assert result.iloc[1]["body_mass_kg"] == 5.0

    def test_missing_data(self):
        """Verify removal of missing body mass."""
        data = pd.DataFrame({
            "species": ["Adelie", "Gentoo"],
            "island": ["Torgersen", "Biscoe"],
            "body_mass_g": [4000, None]
        })

        result = transform(data)

        assert len(result) == 1
        assert result.iloc[0]["species"] == "Adelie"
        assert result.iloc[0]["body_mass_kg"] == 4.0

    def test_loading(self):
        """Verify the saved CSV fields and values."""
        data = pd.DataFrame({
            "species": ["Adelie"],
            "island": ["Torgersen"],
            "body_mass_kg": [3.5]
        })

        with tempfile.TemporaryDirectory() as directory:
            output_path = Path(directory) / "summary.csv"

            load(data, output_path)

            result = pd.read_csv(output_path)

            assert output_path.exists()
            assert list(result.columns) == [
                "species", "island", "body_mass_kg"
            ]
            assert result.iloc[0]["species"] == "Adelie"
            assert result.iloc[0]["island"] == "Torgersen"
            assert result.iloc[0]["body_mass_kg"] == 3.5

    def test_complete_pipeline(self):
        """Verify the complete ETL pipeline."""
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "penguins.csv"
            output_path = Path(directory) / "summary.csv"

            input_path.write_text(
                "species,island,body_mass_g\n"
                "Adelie,Torgersen,3000\n"
                "Adelie,Torgersen,4000\n"
                "Adelie,Torgersen,NA\n"
                "Gentoo,Biscoe,5000\n"
            )

            data = extract(input_path)
            summary = transform(data)
            load(summary, output_path)

            result = pd.read_csv(output_path)

            expected = pd.DataFrame({
                "species": ["Adelie", "Gentoo"],
                "island": ["Torgersen", "Biscoe"],
                "body_mass_kg": [3.5, 5.0]
            })

            pd.testing.assert_frame_equal(result, expected)


if __name__ == "__main__":
    unittest.main()

