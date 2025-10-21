from PneumoniaClassifier.logging.logger import logging
from PneumoniaClassifier.exception.exception import CustomException
import sys
import yaml
import os
import csv


def read_yaml_file(file_path:str)->dict:
    
    try:
        with open(file_path,'rb') as file:
            content=yaml.safe_load(file)
        logging.info(f"yaml file: {file_path} loaded successfully")
        return content
    
    except Exception as e:
        raise CustomException(e,sys) from e
    
def create_directories(path_to_directories:list)->None:
    """
    Create list of directories

    Args:
        path_to_directories (list): List of directory paths to be created
    """
    try:
        for path in path_to_directories:
            os.makedirs(path,exist_ok=True)
    except Exception as e:
        raise CustomException(e, sys) from e
    
def get_label(dataset_path,csv_filename):
    with open(csv_filename, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['filename', 'label'])

        for folder in os.listdir(dataset_path):
            folder_path = os.path.join(dataset_path, folder)

            if os.path.isdir(folder_path):
                # Assign label: 0 for NORMAL, 1 for anything else
                label = 0 if folder.lower() == 'normal' else 1

                for img in os.listdir(folder_path):
                    if not img.startswith('.'): # Exclude hidden files like .DS_Store
                        img_path = os.path.join(folder, img)  # relative path
                        writer.writerow([img_path, label])
    