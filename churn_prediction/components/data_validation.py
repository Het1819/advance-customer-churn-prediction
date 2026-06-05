import os
import sys
import pandas as pd
import yaml

from churn_prediction.logging.logger import logging
from churn_prediction.exception.exception import CustomException

class DataValidation:
    def __init__(self):
        # Define paths based on your project structure
        self.train_path = os.path.join("artifacts", "train.csv")
        self.test_path = os.path.join("artifacts", "test.csv")
        self.schema_path = os.path.join("data_schema", "schema.yaml")
        
        # This file will act as a system flag for the next pipeline step
        self.validation_status_file = os.path.join("artifacts", "validation_status.txt")

    def read_schema(self):
        """Reads the schema.yaml file and returns its content as a dictionary."""
        try:
            with open(self.schema_path, 'r') as file:
                schema = yaml.safe_load(file)
            return schema
        except Exception as e:
            raise CustomException(e, sys)

    def validate_columns(self, dataframe, schema_columns):
        """Checks if all columns defined in the schema exist in the dataframe."""
        try:
            df_columns = list(dataframe.columns)
            schema_cols = list(schema_columns.keys())
            
            validation_status = True
            missing_cols = []
            
            for col in schema_cols:
                if col not in df_columns:
                    validation_status = False
                    missing_cols.append(col)
                    
            return validation_status, missing_cols
        except Exception as e:
            raise CustomException(e, sys)

    def initiate_data_validation(self):
        """Executes the validation process for both train and test datasets."""
        try:
            logging.info("Initiating Data Validation...")
            
            # 1. Load the Data Contract (Schema)
            schema = self.read_schema()
            schema_columns = schema['columns']

            # 2. Load the Datasets
            train_df = pd.read_csv(self.train_path)
            test_df = pd.read_csv(self.test_path)

            # 3. Validate Training Data
            logging.info("Validating Training Data against schema...")
            train_status, train_missing = self.validate_columns(train_df, schema_columns)
            
            # 4. Validate Testing Data
            logging.info("Validating Testing Data against schema...")
            test_status, test_missing = self.validate_columns(test_df, schema_columns)

            # 5. Determine Final Status
            final_status = train_status and test_status

            # 6. Write the status report to the artifacts directory
            with open(self.validation_status_file, 'w') as f:
                f.write(f"Validation_Status: {final_status}\n")
                if not train_status:
                    f.write(f"Missing in Train Dataset: {train_missing}\n")
                if not test_status:
                    f.write(f"Missing in Test Dataset: {test_missing}\n")

            if final_status:
                logging.info(f"Data Validation Successful! Status logged in {self.validation_status_file}")
            else:
                logging.info(f"Data Validation Failed! Check {self.validation_status_file} for missing columns.")

            return final_status

        except Exception as e:
            raise CustomException(e,sys)

# Quick testing block
if __name__ == "__main__":
    validator = DataValidation()
    validator.initiate_data_validation()