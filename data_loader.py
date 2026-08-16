import pandas as pd 
import urllib.request
import zipfile
import os 
import logging 

class DataLoader:
    def __init__(self):
        """Initialises the data loader"""
        self.url_path = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
        self.zip_file = "ml-latest-small.zip"
        self.extracted_folder_path="ml-latest-small"
        self.logger = logging.getLogger(__name__)

    def load_datasets(self):
        """Loads and combines dataset to be used for operations"""

        # Download required files if not present 
        self.download_datasets()

        # Prepare datasets from CSVs
        ratings = pd.read_csv(f'{self.extracted_folder_path}/ratings.csv')
        movies = pd.read_csv(f'{self.extracted_folder_path}/movies.csv')

        # merge the datasets 
        combined_data = pd.merge(movies,ratings,on="movieId")
        return combined_data

    def download_datasets(self):
        """Downloads required resources and extracts them"""

        # Check if zip file already exist
        if not os.path.exists(self.zip_file):
            # Download required resource
            self.logger.debug("Downloading required resources")
            urllib.request.urlretrieve(self.url_path,self.zip_file)

            # Extract content from the zip file 
            with zipfile.ZipFile(self.zip_file,'r') as zipref:
                zipref.extractall()
            self.logger.debug("Required resource downloaded and extracted")
            
            # Cleanup: Remove the zip file from the filesystem
            os.remove(self.zip_file)
        else:
            os.remove(self.zip_file)
            self.logger.warning("Removed stale zip file. Re-run the application")