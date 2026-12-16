# similar_movies.py: the 10 movies most similar to a given movie
import sys
import movie_data_1
import recsys

NEUTRAL_RATING = 2.75
NUM_SIMILAR = 10


def build_matrix(ratings_filename, num_movies, num_users):
    """Returns the ratings matrix as a list of lists: row m is the
    vector of the movie with movie_id m, with one entry per user. Each
    entry is the user's rating minus NEUTRAL_RATING, or 0.0 if the user
    did not rate the movie."""
    matrix = []
    for movie_id in range(num_movies):
        matrix.append([0.0] * num_users)
    with open(ratings_filename) as infile:
        header = infile.readline()
        for line in infile:
            fields = line.removesuffix("\n").split("\t")
            user_id = int(fields[0])
            movie_id = int(fields[1])
            rating = float(fields[2])
            matrix[movie_id][user_id] = rating - NEUTRAL_RATING
    return matrix


def most_similar(source_id, matrix, how_many):
    """Returns a list of (score, movie_id) tuples for the how_many
    movies most similar to movie source_id, most similar first. The
    movie source_id itself is left out."""
    scored = []
    for movie_id in range(len(matrix)):
        if movie_id != source_id:
            score = recsys.similarity(matrix[source_id], matrix[movie_id])
            scored.append((score, movie_id))
    scored = sorted(scored, reverse=True)
    return scored[:how_many]


def main():
    if len(sys.argv) != 2:
        print("usage: python3 similar_movies.py MOVIE_ID")
        return
    source_id = int(sys.argv[1])
    movies_filename = "movies.tsv"
    ratings_filename = "ratings.tsv"
    num_movies = 23136
    num_users = 982
    movies = movie_data_1.read_movies(movies_filename)
    matrix = build_matrix(ratings_filename, num_movies, num_users)
    print(f"Movies similar to {movies[source_id].title}:")
    print("sim\tmovie_id\ttitle")
    for score, movie_id in most_similar(source_id, matrix, NUM_SIMILAR):
        print(f"{score:.3f}\t{movie_id}\t{movies[movie_id].title}")


if __name__ == "__main__":
    main()