import argparse
import csv
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import requests
from bs4 import BeautifulSoup


TOP_ANIME_URL = "https://myanimelist.net/topanime.php"
BASE_DIR = Path(__file__).resolve().parent
ANIME_DIR = BASE_DIR / "animes"


@dataclass(frozen=True)
class Anime:
    rank: str
    name: str
    url: str
    rating: str


def fetch_top_anime(limit: int = 50) -> list[Anime]:
    if limit < 1:
        raise ValueError("limit must be at least 1")

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0 Safari/537.36"
        )
    }
    response = requests.get(TOP_ANIME_URL, headers=headers, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    entries: list[Anime] = []

    for row in soup.select("tr.ranking-list")[:limit]:
        rank_node = row.select_one(".rank")
        name_node = row.select_one("h3")
        link_node = name_node.select_one("a") if name_node else None
        rating_node = row.select_one(".score")

        if not rank_node or not name_node or not link_node or not rating_node:
            continue

        name = name_node.get_text(" ", strip=True)
        url = link_node.get("href")
        if not name or not url:
            continue

        entries.append(
            Anime(
                rank=rank_node.get_text(" ", strip=True),
                name=name,
                url=url,
                rating=rating_node.get_text(" ", strip=True),
            )
        )

    if not entries:
        raise RuntimeError(
            "No anime entries were found. MyAnimeList may have changed its page layout "
            "or blocked the request."
        )
    return entries


def search_animes(animes: Iterable[Anime], query: str) -> list[Anime]:
    needle = query.strip().casefold()
    if not needle:
        return list(animes)
    return [anime for anime in animes if needle in anime.name.casefold()]


def save_animes(animes: Iterable[Anime]) -> Path:
    ANIME_DIR.mkdir(parents=True, exist_ok=True)
    path = ANIME_DIR / "top_anime.csv"
    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=("rank", "anime_name", "url", "rating"),
        )
        writer.writeheader()
        writer.writerows(
            {
                "rank": anime.rank,
                "anime_name": anime.name,
                "url": anime.url,
                "rating": anime.rating,
            }
            for anime in animes
        )
    return path


def print_animes(animes: Iterable[Anime]) -> None:
    for anime in animes:
        print(f"Rank: {anime.rank}")
        print(f"Anime name: {anime.name}")
        print(f"More info: {anime.url}")
        print(f"Rating: {anime.rating}")
        print()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Fetch and save the MyAnimeList top anime rankings."
    )
    parser.add_argument("-s", "--search", help="Find anime whose name contains this text.")
    parser.add_argument(
        "-a",
        "--action",
        choices=("view", "save"),
        help="View matches or save them in the animes folder.",
    )
    parser.add_argument("-n", "--limit", type=int, default=50, help="Maximum entries (default: 50).")
    parser.add_argument(
        "-w",
        "--watch",
        type=int,
        metavar="SECONDS",
        help="Refresh and repeat automatically at this interval.",
    )
    return parser


def run_once(args: argparse.Namespace) -> None:
    animes = fetch_top_anime(args.limit)
    query = args.search
    if query is None:
        query = input(
            "Enter an anime name to search (press Enter to show all): "
        ).strip()

    matches = search_animes(animes, query)
    if not matches:
        print("No matching anime was found. Check the spelling and try again.")
        return

    action = args.action
    if action is None:
        action = input(
            "Choose an action: 'view' to print, 'save' to save, or 'q' to quit: "
        ).strip().lower()
        if action == "q":
            print("Goodbye.")
            return

    if action == "save":
        saved = save_animes(matches)
        print(f"Saved {len(matches)} anime row(s) to {saved}")
    elif action == "view":
        print_animes(matches)
    else:
        print("Invalid action. Choose 'view', 'save', or 'q'.")


def main() -> None:
    args = build_parser().parse_args()
    try:
        if args.watch:
            if args.watch < 1:
                raise ValueError("--watch must be at least 1 second")
            while True:
                run_once(args)
                print(f"Refreshing in {args.watch} seconds...")
                time.sleep(args.watch)
        else:
            run_once(args)
    except (requests.RequestException, ValueError, RuntimeError) as exc:
        raise SystemExit(f"Error: {exc}") from exc


if __name__ == "__main__":
    main()

