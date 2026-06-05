import os
from pathlib import Path
import logging

# Configure logging to see the creation process in the terminal
logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')

project_name = "churn_prediction"

# List of all files and their relative paths
list_of_files = [
    ".github/workflows/main.yml",
    f"{project_name}/__init__.py",
    f"{project_name}/components/__init__.py",
    f"{project_name}/components/data_ingestion.py",
    f"{project_name}/components/data_validation.py",
    f"{project_name}/components/data_transformation.py",
    f"{project_name}/components/model_trainer.py",
    f"{project_name}/pipeline/__init__.py",
    f"{project_name}/pipeline/training_pipeline.py",
    f"{project_name}/pipeline/prediction_pipeline.py",
    f"{project_name}/entity/__init__.py",
    f"{project_name}/entity/config_entity.py",
    f"{project_name}/entity/artifact_entity.py",
    f"{project_name}/utils/__init__.py",
    f"{project_name}/utils/main_utils.py",
    f"{project_name}/utils/s3_syncer.py",
    f"{project_name}/utils/ml_utils/__init__.py",
    f"{project_name}/utils/ml_utils/model.py",
    f"{project_name}/utils/ml_utils/metric/__init__.py",
    f"{project_name}/utils/ml_utils/metric/classification_metric.py",
    f"{project_name}/utils/ml_utils/estimator.py",
    f"{project_name}/constant/__init__.py",
    f"{project_name}/constant/training_pipeline/__init__.py",
    f"{project_name}/exception/__init__.py",
    f"{project_name}/exception/exception.py",
    f"{project_name}/logging/__init__.py",
    f"{project_name}/logging/logger.py",
    "templates/index.html",
    "static/style.css",
    "data_schema/schema.yaml",
    "notebooks/churn_eda.ipynb",
    "app.py",
    "main.py",
    "push_data.py",
    "requirements.txt",
    "Dockerfile",
    ".env",
    "README.md"
]

# Create directories and files
for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    # Create the directory if it doesn't exist
    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory: {filedir} for the file {filename}")

    # Create the file if it doesn't exist or is empty
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, 'w') as f:
            pass
            logging.info(f"Creating empty file: {filepath}")
    else:
        logging.info(f"{filename} already exists")

# Create empty directories that don't have files inside them initially
empty_dirs = ["artifacts", "saved_models"]
for edir in empty_dirs:
    os.makedirs(edir, exist_ok=True)
    logging.info(f"Creating empty directory: {edir}")