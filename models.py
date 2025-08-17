
class Movie:
    def __init__(self, data):
        self.id = data.get("id")
        self.title = data.get("title") or data.get("name")
        self.release_date = data.get("release_date") or data.get("first_air_date")
        self.overview = data.get("overview")
        self.poster_path = data.get("poster_path")
        self.vote_average = data.get("vote_average")
        self.genres = [genre["name"] for genre in data.get("genres", [])]
        self.cast = data.get("credits", {}).get("cast", [])
        self.reviews = data.get("reviews", {}).get("results", [])

    def get_full_poster_url(self):
        if self.poster_path:
            return f"https://image.tmdb.org/t/p/w500{self.poster_path}"
        return "https://via.placeholder.com/500x750?text=Sin+Imagen"

    def get_release_year(self):
        return self.release_date.split("-")[0] if self.release_date else "N/A"
