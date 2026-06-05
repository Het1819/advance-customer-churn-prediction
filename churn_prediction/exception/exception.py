import sys
from churn_prediction.logging.logger import logging

def error_message_detail(error, error_detail: sys):
    """Extracts the exact file name and line number where the error occurred."""
    _, _, exc_tb = error_detail.exc_info()
    file_name = exc_tb.tb_frame.f_code.co_filename
    line_number = exc_tb.tb_lineno
    
    error_message = "Error occurred in python script name [{0}] line number [{1}] error message [{2}]".format(
        file_name, line_number, str(error)
    )
    return error_message

class CustomException(Exception):
    def __init__(self, error_message, error_detail: sys):
        # Initialize the base Exception class
        super().__init__(error_message)
        # Generate the detailed error message using the function above
        self.error_message = error_message_detail(error_message, error_detail=error_detail)
    
    def __str__(self):
        return self.error_message

# Quick testing block
if __name__ == "__main__":
    try:
        a = 1 / 0
    except Exception as e:
        logging.info("Divide by Zero error triggered for testing.")
        # We pass 'sys' to capture the traceback
        raise CustomException(e, sys)