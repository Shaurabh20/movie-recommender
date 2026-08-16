import pandas as pd

class MovieHelper:
    def __init__(self,movies_dataset):
        """Initializes the movie helper"""
        self.movies_dataset = movies_dataset

    def search_movie(self,keyword):
        """Search movie based on keyword. Returns movie Id and Title of matched results"""

        matches=self.movies_dataset[self.movies_dataset['title'].str.contains(keyword, case=False, na=False)]
        matches = matches[['movieId', 'title']].drop_duplicates()
        return matches

    def get_movie_name(self, movie_id):
        """Return the title for a movie ID."""
        movie = self.movies_dataset.loc[
            self.movies_dataset['movieId'] == movie_id,
            'title'
        ]
        if movie.empty:
            raise Exception(f"Movie Id {movie_id} does not exist in the records")
        return movie.iloc[0]