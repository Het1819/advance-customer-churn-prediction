from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class DataIngestionConfig:
    root_dir: Path
    raw_data_path: Path
    train_data_path: Path
    test_data_path: Path

@dataclass(frozen=True)
class DataValidationConfig:
    root_dir: Path
    schema_path: Path
    train_data_path: Path
    test_data_path: Path