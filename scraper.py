import requests
from bs4 import BeautifulSoup

req = requests.get("https://myanimelist.net/topanime.php")

soup = BeautifulSoup(req.content, "html.parser")

all_anime = soup.find_all("h3")

print("These are the list of Top Anime according to MAL website \n")

# print(all_anime)
for anime in all_anime:
    li_anime =anime.text
    print(li_anime)

total_c = len(li_anime)

print(f"These are  {total_c} here in the list  \n")
# print(f"These are {len(textanimne)} top animes mentioned in the My anime list \n{textanimne} ")   



