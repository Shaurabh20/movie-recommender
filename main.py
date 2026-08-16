from data_loader import DataLoader
from recommender import MovieRecommender
from movie_helper import MovieHelper
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - [%(levelname)s] - %(name)s - %(message)s'
)

logger = logging.getLogger(__name__)

def get_user_input():
        """Receives and returns user input"""
        logger.info("Welcome to the Movie recommendation system. Note: This application uses static data from external library.")
        logger.info("You can select the following options as input:")
        logger.info("1. Find movie recommendation based on movie Id")
        logger.info("2. Get movie Id for movie you like")
        return int(input("Enter your choice: "))

def get_movie_id():
    """Get movie id from the user"""
    try:
        return int(input("Enter the id of the movie you liked: "))
    except ValueError:
        logger.error("Movie ID must be a number.")
        return None
    
def main():
    try:
        # Load the dataset
        data_loader = DataLoader()
        movies_dataset = data_loader.load_datasets()

        # Get user input
        user_input = get_user_input()

        # Initialize the helper classes
        movie_helper = MovieHelper(movies_dataset)
        recommender = MovieRecommender(movies_dataset)

        match user_input:
            case 1:
                target_movie = get_movie_id()
                if target_movie is None:
                    return

            case 2:
                keywords = input("Enter the keywords for movie search: ")
                suggested_movies = movie_helper.search_movie(keywords)
                logger.info(
                    "List of movies with matching keywords:\n%s",
                    suggested_movies
                )
                return
            
            case _:
                logger.warning("Invalid input provided.")
                return
        
        # Get movie title using its id
        movie=movie_helper.get_movie_name(target_movie)
        logger.info(f"\nIf you liked '{movie}', you might like:\n")

        # Get movie recommendation based on movie liked
        recommendations = recommender.get_recommendations(movie)
        print(recommendations.to_markdown(tablefmt="grid"))

        # Plot recommendation graph
        plot_graph = recommender.plot_recommendations(movie,recommendations)
        logger.info(plot_graph)
    
    except Exception as e:
        logger.error(f"Unwanted error appeared: {e}")

if __name__ == "__main__":
    main()
