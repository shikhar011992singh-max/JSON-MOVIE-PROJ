# CHALLNG--JSON MOVIE TRACKER PROJ...

import os
import json 

FILENAME = "movies.json"

def load_movies():
      if not os.path.exists(FILENAME):
            return []
      with open(FILENAME, "r", encoding="utf-8") as f:
            return json.load(f)

def save_movies(movies):
      with open(FILENAME,"w", encoding="utf-8") as f:
            json.dump(movies, f, indent=2)

def add_movies(movies):
      title = input("enter movie name: ").strip().lower()

      if any(movie["title"].lower() == title for movie in movies):
            print("movie exists")
            return
      genre = input(" Genre: ").strip().lower()
      try:
            rating = float(input("enter rating(0-10): "))
            if not (0 <= rating <= 10):
                  raise ValueError
      except ValueError:
            print("enter valid number")
            return

      movies.append({"title": title, "genre": genre, "rating":
      rating})
      save_movies(movies)
      print("Movie added ✅ ")

def search_movies(movies):
      term = input("enter title or genre: ").strip().lower()

      results = [
            movie for movie in movies
            if term in movie['title'].lower() or term in movie
            ['genre'].lower()

      ]
      if not results:
            print("No results ")
            return
      print(f" Found {len(results)} result(s)")

      for movie in results:
            print(f"{movie["title"]} -- {movie["genre"]} -- {movie["rating"]}")

def view_movie(movies):
      if not movies:
            print("no movies in db")
            return
      print("-"* 30)
      for movie in movies:
            print(f"{movie["title"]} -- {movie["genre"]} -- {movie["rating"]}")
      print("-"* 30)


      
def run_movie_db():
      movies = load_movies()

      while True:
            print("\n 🍿 Mymoviedb")
            print("1. Add movie")
            print("2. View movies")
            print("3. Search movie")
            print("4. Exit ")

            choice = input("choose option(1-4): ").strip()
            match choice:
                case "1": add_movies(movies)
                case "2": view_movie(movies)
                case "3": search_movies(movies)
                case "4": break
                case _: print("enter valid choice ")

if __name__ == "__main__":
      run_movie_db()


      

