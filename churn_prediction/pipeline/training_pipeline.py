import sys
from churn_prediction.logging.logger import logging
from churn_prediction.exception.exception import CustomException

# Import your components
from churn_prediction.components.data_ingestion import DataIngestion
from churn_prediction.components.data_validation import DataValidation

class TrainPipeline:
    def __init__(self):
        pass

    def start_data_ingestion(self):
        try:
            logging.info("======= Starting Data Ingestion Phase =======")
            data_ingestion = DataIngestion()
            # This returns the paths to train.csv and test.csv
            ingestion_output = data_ingestion.initiate_data_ingestion()
            logging.info("======= Data Ingestion Phase Completed =======\n")
            return ingestion_output
        except Exception as e:
            raise CustomException(e, sys)

    def start_data_validation(self):
        try:
            logging.info("======= Starting Data Validation Phase =======")
            data_validation = DataValidation()
            # In a fully entity-driven pipeline, this would accept ingestion_output as an argument
            validation_output = data_validation.initiate_data_validation()
            logging.info("======= Data Validation Phase Completed =======\n")
            return validation_output
        except Exception as e:
            raise CustomException(e, sys)

    def run_pipeline(self):
        """Runs all components in the exact required sequence."""
        try:
            logging.info("Starting the complete ML Training Pipeline...")
            
            # Step 1: Ingestion
            ingestion_output = self.start_data_ingestion()
            
            # Step 2: Validation
            validation_output = self.start_data_validation()
            
            # Step 3: Transformation (Coming next!)
            # transformation_output = self.start_data_transformation()
            
            logging.info("Pipeline execution successfully completed!")
            
        except Exception as e:
            logging.info("Pipeline execution failed.")
            raise CustomException(e, sys)

if __name__ == "__main__":
    # When you run this file, it executes the entire pipeline in order
    pipeline = TrainPipeline()
    pipeline.run_pipeline()