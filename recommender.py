import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load data
movies = pd.read_csv('movies.csv')
ratings = pd.read_csv('ratings.csv')

print("First movies:", movies.head())
print("First ratings:", ratings.head())

# Prepare genre data
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies['genres'])

# Compute similarity matrix
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

# Map titles to indices
indices = pd.Series(movies.index, index=movies['title']).drop_duplicates()

def recommend_movies(title, cosine_sim=cosine_sim):
    if title not in indices:
        return f"Sorry, '{title}' not found in the database."
    
    idx = indices[title]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x:x[1], reverse=True)
    sim_scores = sim_scores[1:11]  # top 10 results
    
    movie_indices = [i[0] for i in sim_scores]
    return movies['title'].iloc[movie_indices]

if __name__ == "__main__":
    while True:
        user_movie = input("Enter a movie title (or 'exit' to quit): ").strip()
        if user_movie.lower() == 'exit':
            print("Goodbye!")
            break
        
        recommendations = recommend_movies(user_movie)
        if isinstance(recommendations, str):  # error message
            print(recommendations)
        else:
            print(f"Movies similar to '{user_movie}':")
            for i, rec in enumerate(recommendations, 1):
                print(f"{i}. {rec}")
        print()
