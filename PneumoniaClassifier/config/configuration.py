import os
from PneumoniaClassifier.constants import *
from PneumoniaClassifier.utils.utils import read_yaml_file, create_directories
from PneumoniaClassifier.entity.config_entity import (DataIngestionConfig)



class ConfigurationManager:
    def __init__(self, config_filepath =CONFIG_FILE_PATH ):

        self.config = read_yaml_file(config_filepath)
        artifacts_root = self.config.get("artifacts_root")
        if not artifacts_root:
            raise KeyError("Missing 'artifacts_root' in config file")
        create_directories([artifacts_root])


    
    def get_data_ingestion_config(self) -> DataIngestionConfig:
        config = self.config.get("data_ingestion", {})

        root_dir = config.get("root_dir")
        source_URL = config.get("source_URL")
        local_data_file = config.get("local_data_file")

        if not root_dir or not source_URL or not local_data_file:
            raise KeyError("Missing keys in 'data_ingestion' section of config")

        create_directories([root_dir])

        data_ingestion_config = DataIngestionConfig(
            root_dir=root_dir,
            source_URL=source_URL,
            local_data_file=local_data_file
        )

        return data_ingestion_config