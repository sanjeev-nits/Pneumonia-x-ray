from PneumoniaClassifier.logging.logger import logging
from PneumoniaClassifier.exception.exception import CustomException
from PneumoniaClassifier.entity.config_entity import DataIngestionConfig
from PneumoniaClassifier.utils.utils import get_label
import sys
import os

from dotenv import load_dotenv
load_dotenv()
os.environ['KAGGLE_USERNAME']=os.getenv("KAGGLE_USERNAME")
os.environ['KAGGLE_KEY']=os.getenv("KAGGLE_KEY") 
from kaggle import api


class DataIngestion:
    def __init__(self,config:DataIngestionConfig):
        try:
            logging.info(f"{'>>'*20} Data Ingestion {'<<'*20}")
            self.config=config
        except Exception as e:
            raise CustomException(e, sys) from e
        
    def download_data(self)->str:
        try:
            logging.info(f"Downloading data from {self.config.source_URL} to {self.config.local_data_file}")
            os.makedirs(self.config.root_dir,exist_ok=True)
            api.dataset_download_files(self.config.source_URL, path=self.config.local_data_file, unzip=True)
            logging.info(f"Data downloaded successfully to {self.config.local_data_file}")

            return self.config.local_data_file
        
        except Exception as e:
            raise CustomException(e, sys) from e
    
    def set_lable(self):
        try:
            get_label(self.config.local_data_file+'/test',self.config.local_data_file+'/test/test.csv')
            get_label(self.config.local_data_file+'/train',self.config.local_data_file+'/train/train.csv')
            get_label(self.config.local_data_file+'/val',self.config.local_data_file+'/val/val.csv')
            logging.info("Asined the lable in train test and validation")
        except Exception as e:
            raise CustomException(e, sys) from e
