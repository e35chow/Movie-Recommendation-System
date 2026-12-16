# movie_data.py: the Movie class and a function to read movies.tsv


class Movie:
    """One row of movies.tsv."""

    def __init__(self, movie_id, title, genres):
        self.movie_id = movie_id
        self.title = title
        self.genres = genres


def read_movies(movies_filename):
    """Returns a list of the Movies in movies_filename, in file order.
    In the z dataset, the Movie with movie_id m is at index m."""
    movies = []
    with open(movies_filename) as infile:
        header = infile.readline()
        for line in infile:
            fields = line.removesuffix("\n").split("\t")
            movies.append(Movie(int(fields[0]), fields[1], fields[2]))
    return movies