# 🧾 Anime Scraper

A Python command-line scraper that fetches anime rankings from [MyAnimeList](https://myanimelist.net/topanime.php) and optionally saves the results.

## 📌 Features

* Fetches the top 50 entries by default
* Case-insensitive partial-name search
* View results in the terminal
* Save matching entries to `animes/top_anime.csv`
* Optional refresh interval for watch mode
* HTTP timeouts and clear errors for network or page-layout failures

## Requirements

* Python 3.9 or newer
* Internet access

## Installation

```bash
git clone https://github.com/charansaics/Animescraper.git
cd Animescraper
python -m pip install -r requirements.txt
```

## Usage

```bash
python scraper.py
```

The script prompts for a search term and action. To run non-interactively:

```bash
python scraper.py --search "fullmetal" --action view
python scraper.py --search "one piece" --action save
python scraper.py --limit 25 --action view
python scraper.py --action view --watch 300
```

CLI options:

| Option | Description |
| --- | --- |
| `-s`, `--search` | Case-insensitive partial title search |
| `-a`, `--action` | `view` or `save` |
| `-n`, `--limit` | Number of rankings to fetch (default: 50) |
| `-w`, `--watch SECONDS` | Refresh repeatedly at the given interval |
| `-h`, `--help` | Show command help |

## 📁 Sample Output

Saving results creates or replaces `animes/top_anime.csv`:

```csv
rank,anime_name,url,rating
1,Fullmetal Alchemist: Brotherhood,https://myanimelist.net/anime/5114/Fullmetal_Alchemist__Brotherhood,9.11
```

## Testing

```bash
python -m unittest discover -v
```

## Notes

* Each save replaces `animes/top_anime.csv` with the current matching results.
* Older numbered `.txt` files already in `animes/` are not modified or removed.
* Rankings and markup may change; the scraper will report layout or connection failures.
* Use reasonable refresh intervals in watch mode and respect MyAnimeList's terms and usage policies.

## 📄 License

This project is licensed under the MIT License.

