from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DataIngestionConfig:
    root_dir: Path
    source_URL: str
    local_data_file: Path

@dataclass(frozen=True)
class DataTransformConfig:
    train_root: Path
    test_root: Path
    val_root: Path
    transform_root_dir: Path


