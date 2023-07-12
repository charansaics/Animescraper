import requests
from bs4 import BeautifulSoup
import time

req = requests.get("https://myanimelist.net/topanime.php")

soup = BeautifulSoup(req.content, "html.parser")

animes = soup.find_all(class_ ="ranking-list")


print("\n---------Sashiburidana!!!------------\nWelcome to the Anime scraper,\n \nHere you can check and save the Top 50 anime info\n")
user_input = input("Enter anime name You want to check or Press any key to continue: ")
print("")
user_res = input("Press 'Y' to check without saving and Press 'W' to save info in your animes folder or GG to quit: ").lower()


def t_anime():
    for index,anime in enumerate(animes):

        anime_name = anime.find("h3", class_ ="hoverinfo_trigger fl-l fs14 fw-b anime_ranking_h3").text
        
        more_info = anime.find(class_ ="hoverinfo_trigger fl-l ml12 mr8")["href"]
        rating = anime.find(class_ ="score ac fs14").text
        rank = anime.find(class_ ="rank ac").text.strip()
        if user_res=="y":
            print(f"Rank:{rank}")
            print(f"Anime name: {anime_name}")
            print(f"More info :{more_info}")
            print(f"Ratin: {rating}")
            print()
      
    
        if user_input in anime :
            print(f"Rank:{rank}")
            print(f"Anime name: {anime_name}")
            print(f"More info :{more_info}")
            print(f"Ratin: {rating}")
            if user_input not in anime:
                print(" Gomen!!! Anime is not found , Kindly check your spelling with proper word casing")

 

        if user_res == "w":
            with open(f"animes\{index}.txt", "w") as f:
                f.write(f"Rank:{rank}\n")
                f.write(f"Anime name: {anime_name}\n")
                f.write(f"More info :{more_info}\n")
                f.write(f"Ratin: {rating}\n")
            print(f"info is saved in Animes folder {index}.txt file")
        elif user_res == "gg":
            quit()
        else:
            print("You had entered invalid input")

if __name__ == "__main__":
    while True:
        t_anime()
        print("")
        end_in = input("Press 'Q' to quit or 'S' to run in background: ").lower()
        if end_in == "q":
            quit()
        else:
            time.sleep(60)

    





