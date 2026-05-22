import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def create_movie_dataset():
    movies_data = {
        'movies_id': [1, 2, 3, 4, 5, 6, 7, 8],
        'title': [
            'The Dark Knight',
            'Avengers: Endgame',
            'Interstellar',
            'Inception',
            'The Conjuring',
            'Insidious',
            'The Hangover',
            'Superbad'
        ],
        'genres': [
            'Action Crime Drama',
            'Action Sci-Fi Adventure',
            'Sci-Fi Adventure Drama',
            'Sci-Fi Action Thriller',
            'Horror Mystery Thriller',
            'Horror Mystery',
            'Comedy',
            'Comedy Romance'
        ],
        'description': [
            'Batman fights crime in Gotham city against the Joker.',
            'Earth mightiest heroes team up to defeat Thanos in space.',
            'A team of explorers travel through a wormhole in space to save humanity.',
            'A thief who steals corporate secrets through use of dream-sharing technology.',
            'Paranormal investigators help a family terrorized by a dark presence.',
            'A family looks to prevent evil spirits from trapping their comatose child.',
            'Three buddies wake up from a bachelor party in Las Vegas with no memory.',
            'Two co-dependent high school seniors forced to deal with separation anxiety.'
        ]
    }
    df = pd.DataFrame(movies_data)
    df['combined_features'] = df['genres'] + " " + df['description']
    return df
def get_recommendations(movie_title, df, num_recommendations=2):
    df['title_lower'] = df['title'].str.lower()
    search_title = movie_title.lower()
    
    if search_title not in df['title_lower'].values:
        return f"Sorry, '{movie_title}' was not found in the database. Please try another movie!"
        
    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(df['combined_features'])
    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
    
    idx = df[df['title_lower'] == search_title].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    movie_indices = [i[0] for i in sim_scores[1:num_recommendations + 1]]
    return df['title'].iloc[movie_indices].tolist()
def main():
    df = create_movie_dataset()
    print("=========================================")
    print("       AI MOVIE RECOMMENDATION SYSTEM    ")
    print("=========================================")
    print("\nAvailable Movies in Database:")
    for t in df['title']:
        print(f" -> {t}")
    print("=========================================")
    while True:
        user_choice = input("\nEnter a movie title to get recommendations (or type 'exit' to quit): ").strip()
        if user_choice.lower() == 'exit':
            print("Thank you for using the Recommendation System! Goodbye! 👋")
            break
        print(f"\nFinding recommendations for '{user_choice}'....")
        results = get_recommendations(user_choice, df)
        if isinstance(results, list):
            print("\nTop Recommended Movies for you:")
            for idx, movie in enumerate(results, 1):
                print(f" {idx}. {movie}")
        else:
            print(results)
        print("-" * 40)
if __name__ == "__main__":
    main()