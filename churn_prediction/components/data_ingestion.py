import os
import sys
import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from dotenv import load_dotenv

from churn_prediction.logging.logger import logging
from churn_prediction.exception.exception import CustomException
import sys

# Load environment variables from .env file
load_dotenv()

class DataIngestion:
    def __init__(self):
        # 1. Database Configuration
        self.db_url = os.getenv("SUPABASE_DB_URL")
        self.table_name = "churn_data"
        
        if self.db_url and self.db_url.startswith("postgres://"):
            self.db_url = self.db_url.replace("postgres://", "postgresql://", 1)
        
        # 2. Artifact Output Paths
        self.artifact_dir = "artifacts"
        self.raw_data_path = os.path.join(self.artifact_dir, "raw.csv")
        self.train_data_path = os.path.join(self.artifact_dir, "train.csv")
        self.test_data_path = os.path.join(self.artifact_dir, "test.csv")

    def download_data_fast(self):
        """Uses PostgreSQL native COPY command to stream data directly to disk."""
        try:
            print("Connecting to Supabase using raw connection...")
            engine = create_engine(self.db_url)
            raw_conn = engine.raw_connection()
            
            print(f"Executing high-speed COPY export to {self.raw_data_path}...")
            with open(self.raw_data_path, 'w', encoding='utf-8') as f:
                with raw_conn.cursor() as cursor:
                    # CRITICAL FIX: Tell the active session to disable its kill-switch
                    print("Disabling connection timeouts...")
                    cursor.execute("SET statement_timeout = 0;")
                    
                    # COPY TO STDOUT dumps the table data instantly
                    print("Downloading 1,000,000 rows. Please wait...")
                    cursor.copy_expert(f"COPY {self.table_name} TO STDOUT WITH CSV HEADER", f)
                    
            raw_conn.close()
            print("Data successfully dumped to disk!")
            
        except Exception as e:
            raise CustomException(e, sys)

    def initiate_data_ingestion(self):
        """Executes the ingestion process, splits the data, and saves artifacts."""
        try:
            # 1. Start Line
            logging.info("Initiating Data Ingestion Component")
            os.makedirs(self.artifact_dir, exist_ok=True)
            
            # 2. External Interaction
            logging.info("Attempting to connect to Supabase and download raw data...")
            self.download_data_fast()
            logging.info(f"Raw data successfully downloaded to {self.raw_data_path}")
            
            df = pd.read_csv(self.raw_data_path)
            
            # 3. Key Milestone & Metrics
            logging.info("Performing train-test split (80/20)")
            train_set, test_set = train_test_split(df, test_size=0.2, random_state=42)
            
            train_set.to_csv(self.train_data_path, index=False, header=True)
            logging.info("Successfully saved train and test datasets into artifacts directory.")
            
            # 4. Finish Line
            test_set.to_csv(self.test_data_path, index=False, header=True)
            
            logging.info("Data Ingestion Component completed successfully.")
            return (self.train_data_path, self.test_data_path)

        except Exception as e:
            logging.info("Exception occurred in Data Ingestion Component")
            raise CustomException(e, sys)

if __name__ == "__main__":
    ingestion = DataIngestion()
    ingestion.initiate_data_ingestion()