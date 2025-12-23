import json

with open("anime_data.json", "r", encoding="utf-8") as f:
    anime_list = json.load(f)

def find_anime(anime_need):
    anime_need_use = anime_need.lower()

    for anime in anime_list:
        if anime_need_use in anime["title"].lower():
            return anime
        
    print("anime not found cuh")
    


def get_recom():

    user_anime = input("Anime Name: ")
    animez = find_anime(user_anime)
    animez_genres = animez["genres"]
    animes_matched = []
    
    for anime1 in anime_list:

        counter = 0

        for genre in anime1["genres"] :
            if genre in animez_genres :
                counter +=1
        if counter >0:
            animes_matched.append({
                    "title": anime1["title"],
                    "matches": counter
                    })

    animes_matched.sort(key=lambda x: x["matches"], reverse=True)
    top_5 = animes_matched[1:6]

    for anime in top_5:
        print(anime["title"])
    return top_5

def find_anime_index(anime_name):
    anime_name_lower = anime_name.lower()
    index = 0
    for anime in anime_list:
        if anime_name_lower in anime["title"].lower():
            return index
        index += 1
    print("Anime not found")
    return None

