import movie_data_1
import find_movie_1
import similar_movies_1
import recsys
class Movie:
    """One row of movies.tsv."""

    def __init__(self, movie_id, title, genres):
        self.movie_id = movie_id
        self.title = title
        self.genres = genres
def main():
    for i in range(10):
        print()
    name = start_sequence()
    entered_number = None
    while entered_number != 4:  
        entered_number = menue_option()
        if entered_number == 1:
            rate_a_movie()
        if entered_number == 2:
            show_ratings()
        if entered_number == 3:
            recommendations()
        if entered_number == 4:
            print(f"Thank you for using the app {name}! Hope to see you soon")
            return None
def recommendations():

    ratings = []

    try:
        ratings_file = open("ratings_file.txt", "r")
    except Exception:
        print("Please rate some movies first!")
        return

    for line in ratings_file:
        row = line.removesuffix("\n").split("\t")
        movie_id = int(row[0])
        rating = float(row[3])
        ratings.append((movie_id, rating))

    ratings_file.close()

    if len(ratings) == 0:
        print("Please rate some movies first!")
        return

    movies = movie_data_1.read_movies("movies.tsv")
    matrix = similar_movies_1.build_matrix("ratings.tsv", 23136, 982)

    scores = [0] * len(movies)

    print("Calculating recommendations. This may take some time.")
    print()

    for movie_id, rating in ratings:
        centered = rating - 2.75

        for i in range(len(movies)):
            sim = recsys.similarity(matrix[movie_id], matrix[i])

            if sim > 0:
                scores[i] += sim * centered

    rated_ids = []
    for movie_id, rating in ratings:
        rated_ids.append(movie_id)

    recommended = []

    for i in range(len(movies)):
        if scores[i] > 0 and i not in rated_ids:
            recommended.append((scores[i], i))

    recommended.sort(reverse=True)

    print("Your recommended movies:")
    counter = 0
    for score, movie_id in recommended[:10]:
        counter += 1
        print(f"{counter}. {movies[movie_id].title}")
def show_ratings():
    try:
        ratings_file = open("ratings_file.txt","r")
    except Exception:
        print("You have not rated any movies. Please rate a movie")
        return
    counter = 0
    print("You have rated the following movies!")
    print()
    print("Number\tMovie Name\tRating")
    for line in ratings_file:
        counter = counter +1
        row = line.removesuffix("\n").split("\t")
        print(f"{counter}\t{row[1]}\t{row[3]}")
    print()
    return

def rate_a_movie():
    movie_list = [0]
    while movie_list == [0]:
        movie_search_title = input("Search for movie title: ").lower()
        print()
        movie_list = find_movie_1.search_text(movie_search_title)
        movie_list_cut = movie_list[1:]
        if len(movie_list) == 1:
            print("No corresponding movies. Please try again")
            print()
    counter = 0

    for movie in movie_list_cut[:10]:
        counter += 1
        print(f"{counter}. {movie.split("\t")[1]}")

    if len(movie_list_cut) > 10:
        user_answer = input("Type 'more' to see the full list, else press enter: ")
        print()

        if user_answer == "more":
            for movie in movie_list_cut[10:]:
                counter += 1
                print(f"{counter}. {movie}")
    movie_name = None
    while movie_name is None:
        try:
            movie_name = int(input("Select which movie you wish to rate (enter the number): "))
            print()
            movie_csv_line = movie_list[movie_name]
            print(f"You wish to rate {movie_list[movie_name].split("\t")[1]}")
        except:
            movie_name = None
            print("Please enter a valid movie number")
    given_rating = None
    while given_rating is None:
        try:
            given_rating = input(f"What rating do you wish to give {movie_list[movie_name].split("\t")[1]}? Enter a number between 0.5 and 5 in steps of 0.5 where 5 is the best:")
            given_rating = float(given_rating)
            print()
            if (given_rating > 5.0) or (given_rating < 0.5) or ((given_rating*10)%5 != 0):
                given_rating = None
                raise TypeError
                
        except Exception:
            given_rating = None
            # # given_rating = float(input(f"Invalid Number : Please enter a number between 0.5 and 5 in steps of 0.5 where 5 is the best:"))
            # given_rating = float(input(f"Please enter a number between 0.5 and 5 in steps of 0.5 where 5 is the best:"))
            # print()
    try: 
        ratings_file = open("ratings_file.txt","r")
    except Exception:
        ratings_file = open("ratings_file.txt", "x")
    ratings_file.close()
    ratings_file = open("ratings_file.txt", "a")
    ratings_file.write(f"{movie_csv_line}\t{given_rating}\n")
    print()
    print(f"You rated {movie_csv_line.split("\t")[1]} {given_rating}/5!")
    print("Your rating has been recorded")
    ratings_file.close    
    return
def menue_option():
    print()
    print("Welcome to the menu!")
    print("1. Rate a movie")
    print("2. Show my rating")
    print("3. Get recommendations")
    print("4. Quit")
    entered_number = None
    while entered_number is None: 
        try:
            entered_number = int(input("Choose 1 to 4:"))
        except:
            if ValueError:
                entered_number = None
                print("Please enter a whole number!")
    return entered_number
def start_sequence():
    try:
        name = None
        name_file = open("name_file.txt", "r")
        name = name_file.readline()
        name_file.close()
        print(f"Hello {name}!!!")
    except:
        Exception
    if name is None:
        print("Welcome to your movie recommendations app! Glad you finally caught up with the trend!")
        print("What is your name")
        name_file = open("name_file.txt", "w")
        name = input("Enter your name:")
        name_file.write(f"{name}")
        print(f"Hello {name}!!!")
    return name
if __name__ == "__main__":
    main()