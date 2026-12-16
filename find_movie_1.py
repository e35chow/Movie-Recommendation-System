import sys
import movie_data_1


def main():
    search_input = input("enter movie name")
    search_text(search_input)
    # if len(sys.argv) != 2:
    #     print('usage: python3 find_movie.py "PART OF A TITLE"')
    #     return
    # search_text = sys.argv[1].lower()
    # movies = movie_data_1.read_movies("movies.tsv")
    # for movie in movies:
    #     if search_text in movie.title.lower():
    #         print(f"{movie.movie_id}\t{movie.title}\t{movie.genres}")

def search_text(search_input):
    search_text = search_input.lower()
    movies = movie_data_1.read_movies("movies.tsv")
    movie_list = [0]
    for movie in movies:
        print('\a',end="")
        if search_text in movie.title.lower():
            movie_list.append(f"{movie.movie_id}\t{movie.title}\t{movie.genres}")
    return movie_list

if __name__ == "__main__":
    main()