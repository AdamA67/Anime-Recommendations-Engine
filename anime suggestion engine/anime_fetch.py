import requests
import json
import time

def fetch_top_anime(pages=10):
    """Fetch top anime from Jikan API"""
    all_anime = []
    
    for page in range(1, pages + 1):
        print(f"Fetching page {page}/{pages}...")
        
        response = requests.get(
            "https://api.jikan.moe/v4/top/anime",
            params={"page": page}
        )
        
        if response.status_code == 200:
            data = response.json()
            
            for anime in data["data"]:
                all_anime.append({
                    "mal_id": anime["mal_id"],
                    "title": anime["title"],
                    "genres": [g["name"] for g in anime["genres"]],
                    "score": anime["score"],
                    "synopsis": anime["synopsis"],
                    "episodes": anime["episodes"],
                    "image_url": anime["images"]["jpg"]["image_url"]
                })
        else:
            print(f"Error on page {page}: {response.status_code}")
        
        # Jikan rate limit - wait 1 second between requests
        time.sleep(1)
    
    return all_anime

# Fetch 10 pages (250 anime)
anime_list = fetch_top_anime(pages=10)

# Save to JSON
with open("anime_data.json", "w", encoding="utf-8") as f:
    json.dump(anime_list, f, indent=2, ensure_ascii=False)

print(f"Done! Saved {len(anime_list)} anime to anime_data.json")