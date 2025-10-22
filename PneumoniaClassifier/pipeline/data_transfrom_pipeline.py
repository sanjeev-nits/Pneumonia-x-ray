from PneumoniaClassifier.config.configuration import ConfigurationManager
from PneumoniaClassifier.components.data_transform import DataTransform
from PneumoniaClassifier.logging.logger import logging
from PneumoniaClassifier.exception.exception import CustomException
import sys



STAGE_NAME = "Data transform stage"

class DatatransformTrainingPipeline:
    def __init__(self):
        pass

    def main(self):
        config = ConfigurationManager()
        data_transform_config = config.get_data_transfrom_config()
        data_transform = DataTransform(config=data_transform_config)
        data_transform.transfrom_data()




if __name__ == '__main__':
    try:
        logging.info(f">>>>>> stage {STAGE_NAME} started <<<<<<")
        obj = DatatransformTrainingPipeline()
        obj.main()
        logging.info(f">>>>>> stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
    except Exception as e:
       
        raise CustomException(e, sys) from e