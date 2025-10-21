from PneumoniaClassifier.config.configuration import ConfigurationManager
from PneumoniaClassifier.components.data_ingestion import DataIngestion
from PneumoniaClassifier.logging.logger import logging
from PneumoniaClassifier.exception.exception import CustomException
import sys
from PneumoniaClassifier.pipeline.data_ingestion_pipeline import DataIngestionTrainingPipeline




STAGE_NAME = "Data Ingestion stage"



try:
    logging.info(f">>>>> stage {STAGE_NAME} started <<<<<<")
    obj = DataIngestionTrainingPipeline()
    obj.main()
    logging.info(f">> stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
except Exception as e:
    raise CustomException(e,sys) from e