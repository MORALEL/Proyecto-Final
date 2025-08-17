
from flask import Flask, render_template, request
from tmdb_client import TMDB_API_Client
from models import Movie

app = Flask(__name__)
client = TMDB_API_Client()

@app.route("/")
def index():
    genre_id = request.args.get("genre")
    genres = client.get_genres()
    movies_data = client.get_popular_movies()

    if genre_id:
        movies_data = [m for m in movies_data if int(genre_id) in m.get("genre_ids", [])]

    movies = [Movie(data) for data in movies_data]
    return render_template("index.html", movies=movies, genres=genres)

@app.route("/search")
def search():
    query = request.args.get("query")
    results = client.search_movies(query)
    movies = [Movie(data) for data in results]
    return render_template("search_results.html", movies=movies, query=query)

@app.route("/movie/<int:movie_id>")
def movie_details(movie_id):
    data = client.get_movie_details(movie_id)
    movie = Movie(data)
    return render_template("movie_details.html", movie=movie)

if __name__ == "__main__":
    app.run(debug=True)

