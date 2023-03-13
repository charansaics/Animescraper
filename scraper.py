import requests
from bs4 import BeautifulSoup
import time

req = requests.get("https://myanimelist.net/topanime.php")

soup = BeautifulSoup(req.content, "html.parser")

animes = soup.find_all(class_ ="ranking-list")

print("Welcome to the Anime scraper, here you can check and extract the Top 50 anime data ")
print("")
user_input = input("Enter anime name to check or Press anything to skip: ")
print("")
user_res = input("Press 'W' to check all the top 50 anime or GG to quit: ").lower()


def t_anime():
    for index, anime in enumerate(animes):

        anime_name = anime.find("h3", class_ ="hoverinfo_trigger fl-l fs14 fw-b anime_ranking_h3").text
        more_info = anime.find(class_ ="hoverinfo_trigger fl-l ml12 mr8")["href"]
        rating = anime.find(class_ ="score ac fs14").text
        rank = anime.find(class_ ="rank ac").text.strip()
        if user_input in anime :
            print(f"Rank:{rank}")
            print(f"Anime name: {anime_name}")
            print(f"More info :{more_info}")
            print(f"Ratin: {rating}")
            if user_input not in anime:
                print("Anime is not found , Kindly check your spelling with proper word casing")

        if user_res == "w":
            with open(f"animes\{index}.txt", "w") as f:
                f.write(f"Rank:{rank}\n")
                f.write(f"Anime name: {anime_name}\n")
                f.write(f"More info :{more_info}\n")
                f.write(f"Ratin: {rating}\n")
            print(f"File saved {index}")
        elif user_res == "gg":
            quit()
        else:
            print("You had entered invalid input")

if __name__ == "__main__":
    while True:
        t_anime()
        print("")
        print("If u wish, run scraper in your Background it will update the Anime list in next 24 hrs  \n \nNever miss the trending anime !!!\n \n")
        end_in = input("Press 'Q' to quit or 'S' to run in background: ").lower()
        if end_in == "q":
            quit()
        else:
            time.sleep(86400)

    





