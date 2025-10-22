from PneumoniaClassifier.config.configuration import ConfigurationManager
from PneumoniaClassifier.components.data_ingestion import DataIngestion
from PneumoniaClassifier.logging.logger import logging
from PneumoniaClassifier.exception.exception import CustomException
import sys
from PneumoniaClassifier.pipeline.data_ingestion_pipeline import DataIngestionTrainingPipeline
from PneumoniaClassifier.pipeline.data_transfrom_pipeline import DatatransformTrainingPipeline




STAGE_NAME = "Data Ingestion stage"



try:
    # STAGE_NAME = "Data Ingestion stage"
    # logging.info(f">>>>> stage {STAGE_NAME} started <<<<<<")
    # obj = DataIngestionTrainingPipeline()
    # obj.main()
    # logging.info(f">> stage {STAGE_NAME} completed <<<<<<\n\nx==========x")

    STAGE_NAME = "Data transform stage"

    logging.info(f">>>>> stage {STAGE_NAME} started <<<<<<")
    obj = DatatransformTrainingPipeline()
    obj.main()
    logging.info(f">> stage {STAGE_NAME} completed <<<<<<\n\nx==========x")
except Exception as e:
    raise CustomException(e,sys) from e