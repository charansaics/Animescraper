Here's a professional and clean **README.md** file for your Anime Scraper project:

---

# 🧾 Anime Scraper

A simple Python-based web scraper that fetches and optionally saves the **Top 50 anime** from [MyAnimeList](https://myanimelist.net/topanime.php) using `requests` and `BeautifulSoup`.

---

## 📌 Features

* Displays the top 50 anime with:

  * **Rank**
  * **Name**
  * **Rating**
  * **More Info Link**
* Search for a specific anime by name.
* Option to:

  * Just view anime info.
  * Save each anime's info to a text file in the `animes/` folder.
* Repeats every 60 seconds if needed (background mode).

---

## 🛠 Technologies Used

* Python 3
* `requests` library
* `beautifulsoup4` for HTML parsing

---

## 🚀 Getting Started

### 📦 Prerequisites

Make sure Python and pip are installed:

```bash
python --version
pip install requests beautifulsoup4
```

---

### 📁 Installation & Running

1. **Clone the repo:**

```bash
git clone https://github.com/your-username/anime-scraper.git
cd anime-scraper
```

2. **Run the script:**

```bash
python anime_scraper.py
```

---

## 🧪 How It Works

1. Scrapes the [Top Anime](https://myanimelist.net/topanime.php) page.
2. Prompts:

   * Enter an anime name to search or press enter to skip.
   * Choose between viewing info, saving info, or quitting.
3. Saves results in the `animes/` folder as `.txt` files (if selected).
4. Optionally reruns every 60 seconds for continuous monitoring.

---

## 📁 Sample Output

```txt
Rank: #1
Anime name: Fullmetal Alchemist: Brotherhood
More info: https://myanimelist.net/anime/5114/Fullmetal_Alchemist__Brotherhood
Rating: 9.10
```

---

## ⚠️ Notes

* Ensure an `animes/` directory exists or will be created in the same folder to save files.
* Handles case sensitivity in anime search (use exact casing for best results).
* Currently limited to scraping the first 50 anime from the page.

---

## 📄 License

This project is licensed under the MIT License.

---

Let me know if you want help improving or restructuring the code too!

