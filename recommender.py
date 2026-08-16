import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import logging
import warnings 
import textwrap 

# Hide the expected division-by-zero warnings
warnings.filterwarnings('ignore', category=RuntimeWarning)

class MovieRecommender:
    def __init__(self,movies_dataset):
        """Initializes the recommender by building the necessary matrices."""
        self.logger = logging.getLogger(__name__)
        self.logger.debug("Initializing recommendation engine (this may take a few seconds)...")
        self.movies_dataset = movies_dataset

        # Calculate mean rating of movies based om title
        self.movie_stats =  pd.DataFrame(self.movies_dataset.groupby('title')['rating'].mean())

        # Add a column representing number of ratings for each movie
        self.movie_stats['nums_ratings'] = self.movies_dataset.groupby('title')['rating'].count()

        # Build the movie matrix
        self.user_movie_matrix = self.movies_dataset.pivot_table(
            index='userId',
            columns='title',
            values='rating'
        )
        self.logger.debug("Engine ready!")
    
    def get_recommendations(self, movie_name, min_reviews=50,top_n=10):
        """Returns top_n similar movies based on Pearosn correlation."""

        # Validate movie exists in the dataset
        if movie_name not in self.user_movie_matrix.columns:
            raise Exception(f"Error: Movie with name {movie_name} does not exist")
        
        # Get rating for the movie 
        movie_rating = self.user_movie_matrix[movie_name]

        # Find the correlation with other movies
        similar_movies = self.user_movie_matrix.corrwith(movie_rating)

        # Clean the data
        corr_data = pd.DataFrame(similar_movies, columns=['Correlation'])
        corr_data.fillna(0,inplace=True)

        # Join with nums_ratings to filter out movies nobody watches
        corr_data = corr_data.join(self.movie_stats[['nums_ratings','rating']])

        # Filter by minimum review and sort by highest correlation
        corr_data = corr_data[corr_data['nums_ratings'] > min_reviews]

        corr_data = corr_data.sort_values(
            by=['Correlation', 'rating','nums_ratings'],
            ascending=[False, False, False]
        )

        # Format the rating to precision 1 
        corr_data['rating'] = corr_data['rating'].round(1)
        
        # Return top_n values
        return corr_data.iloc[1:top_n+1]

    def plot_recommendations(self, target_movie, recommendations):
        """Generates a horizontal bar chart of the recommended movies."""
        
        # 1. Extract the data into NumPy arrays
        movie_titles = recommendations.index.to_numpy()
        correlations = recommendations['Correlation'].to_numpy()
        
        # Wrap long movie titles so they max out at 40 characters per line
        wrapped_titles = [textwrap.fill(title, width=40) for title in movie_titles]
        
        # 2. Use NumPy to generate the exact Y-axis positions for our bars
        y_positions = np.arange(len(movie_titles))
        
        # 3. Create the figure and plot
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # We use a horizontal bar chart (.barh) because movie titles are long
        ax.barh(y_positions, correlations, align='center', color='#4C72B0')
        
        # 4. Format the axes and labels
        ax.set_yticks(y_positions)
        ax.set_yticklabels(wrapped_titles)

        # Put the highest correlation at the top
        ax.invert_yaxis()  
        
        ax.set_xlabel('Pearson Correlation Score')
        
        # Wrap the main title
        wrapped_main_title = textwrap.fill(f"Movies similar to: '{target_movie}'", width=60)
        ax.set_title(wrapped_main_title)
        
        # 5. Display the chart
        plt.tight_layout()
        plt.show()   
    