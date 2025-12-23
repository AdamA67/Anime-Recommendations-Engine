import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from reccomendations import find_anime_index


with open("anime_data.json", "r", encoding="utf-8") as f:
    anime_list = json.load(f)


def extarct_synopsis():
    anime_syn = []
    for anime in anime_list:
        if anime["synopsis"]:
            anime_syn.append(anime["synopsis"])
        else:
            anime_syn.append("")
    return anime_syn

def tf_idf(synopses):
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(synopses)
    return tfidf_matrix

def get_similar_by_synopsis(anime_index, tfidf_matrix, num_results=5):
    anime_vector = tfidf_matrix[anime_index]
    similarities = cosine_similarity(anime_vector, tfidf_matrix)
    
    sim_flat = []
    index = 0
    for value in similarities[0]:  # [0] because it's 2D with one row
        if index != anime_index:   # skip the anime itself
            sim_flat.append((value, index))
        index += 1
    
    sim_flat = sorted(sim_flat, reverse=True)  # highest first
    top = sim_flat[:num_results]
    return top



if __name__ == "__main__":
    synopses = extarct_synopsis()
    tfidf_matrix = tf_idf(synopses)

    user_input = input("Enter anime name: ")
    anime_index = find_anime_index(user_input)
    if anime_index is not None:
        result = get_similar_by_synopsis(anime_index, tfidf_matrix)
        for score, index in result:
            print(anime_list[index]["title"])