import requests
from config import API_KEY

class TMDB_API_Client:
    def __init__(self):
        self.base_url = "https://api.themoviedb.org/3"
        self.api_key = API_KEY

    def get_popular_movies(self):
        url = f"{self.base_url}/movie/popular"
        params = {
            "api_key": self.api_key,
            "language": "es"
        }
        response = requests.get(url, params=params)
        return response.json().get("results", [])
    
    
    def get_top_rated_movies(self):
        url = f"{self.base_url}/movie/top_rated"
        response = requests.get(url, params={"api_key": self.api_key})
        return response.json().get("results", [])

    def get_movies_by_genre(self, genre_id):
        url = f"{self.base_url}/discover/movie"
        params = {
            "api_key": self.api_key,
            "with_genres": genre_id,
            "sort_by": "popularity.desc"
        }
        response = requests.get(url, params=params)
        return response.json().get("results", [])


    def search_movies(self, query):
        url = f"{self.base_url}/search/movie"
        params = {
            "api_key": self.api_key,
            "query": query,
            "language": "es"
        }
        response = requests.get(url, params=params)
        return response.json().get("results", [])

    
    def get_movie_details(self, movie_id):
        url = f"{self.base_url}/movie/{movie_id}"
        params = {
         "api_key": self.api_key,
         "language": "es",
         "append_to_response": "credits,reviews"
        }
        response = requests.get(url, params=params)
        return response.json()
    
    def get_movie_cast(self, movie_id):
        url = f"{self.base_url}/movie/{movie_id}/credits"
        response = requests.get(url, params={"api_key": self.api_key})
        if response.status_code == 200:
            data = response.json()
            return data.get("cast", [])[:5]  # Los primeros 5 actores
        return []


    def get_genres(self):
        url = f"{self.base_url}/genre/movie/list"
        params = {
            "api_key": self.api_key,
            "language": "es"
        }
    
        response = requests.get(url, params=params)
        return response.json().get("genres", [])
