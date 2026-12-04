import csv
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import scraper


class ScraperTests(unittest.TestCase):
    def setUp(self):
        self.animes = [
            scraper.Anime("1", "Fullmetal Alchemist: Brotherhood", "https://example.com/1", "9.10"),
            scraper.Anime("2", "Steins;Gate", "https://example.com/2", "9.07"),
        ]

    def test_search_is_case_insensitive_and_supports_partial_names(self):
        matches = scraper.search_animes(self.animes, "FULLMETAL")
        self.assertEqual(matches, [self.animes[0]])

    def test_search_without_query_returns_all_animes(self):
        self.assertEqual(scraper.search_animes(self.animes, ""), self.animes)

    def test_save_animes_writes_csv_to_output_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            output_dir = Path(directory)
            with patch.object(scraper, "ANIME_DIR", output_dir):
                saved = scraper.save_animes(self.animes)

            self.assertEqual(saved, output_dir / "top_anime.csv")
            with saved.open(newline="", encoding="utf-8") as csv_file:
                rows = list(csv.DictReader(csv_file))

            self.assertEqual(
                list(rows[0]),
                ["rank", "anime_name", "url", "rating"],
            )
            self.assertEqual(rows[0]["anime_name"], "Fullmetal Alchemist: Brotherhood")
            self.assertEqual(rows[1]["rating"], "9.07")

    def test_fetch_rejects_invalid_limit(self):
        with self.assertRaises(ValueError):
            scraper.fetch_top_anime(0)


if __name__ == "__main__":
    unittest.main()
