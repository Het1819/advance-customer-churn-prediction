import os
import sys
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import io  # Required for the in-memory buffer

# Load environment variables from .env file
load_dotenv()

class DataExtraction:
    def __init__(self):
        try:
            self.db_url = os.getenv("SUPABASE_DB_URL")
            
            if self.db_url and self.db_url.startswith("postgres://"):
                self.db_url = self.db_url.replace("postgres://", "postgresql://", 1)
                
            self.engine = create_engine(self.db_url, pool_pre_ping=True)
            print("Database engine initialized successfully.")
        except Exception as e:
            print(f"Error connecting to Supabase: {e}")
            sys.exit(1)

    def push_csv_to_supabase(self, file_path, table_name):
        try:
            print(f"Streaming data from {file_path} using fast COPY method...")
            
            # Since COPY avoids parameter limits, we can use massive chunks!
            chunk_size = 100000  
            total_inserted = 0
            
            for i, chunk in enumerate(pd.read_csv(file_path, chunksize=chunk_size)):
                chunk.columns = chunk.columns.str.strip()
                
                # Step 1: Create or drop the table using Pandas
                if i == 0:
                    print("Initializing table schema...")
                    # We only push 0 rows here. This acts as a clean slate, 
                    # replacing the table and setting up the column data types.
                    chunk.head(0).to_sql(
                        name=table_name, 
                        con=self.engine, 
                        if_exists='replace', 
                        index=False
                    )
                
                # Step 2: Convert the DataFrame chunk into an in-memory CSV string
                buffer = io.StringIO()
                # index=False and header=False because COPY just needs raw row data
                chunk.to_csv(buffer, index=False, header=False)
                buffer.seek(0) # Reset the buffer read-position to the beginning
                
                # Step 3: Extract the raw connection to bypass SQLAlchemy overhead
                raw_conn = self.engine.raw_connection()
                try:
                    with raw_conn.cursor() as cursor:
                        # PostgreSQL native bulk load command
                        cursor.copy_expert(f"COPY {table_name} FROM STDIN WITH CSV", buffer)
                    raw_conn.commit()
                except Exception as db_e:
                    raw_conn.rollback()
                    raise db_e
                finally:
                    raw_conn.close()
                
                total_inserted += len(chunk)
                print(f"Inserted batch {i+1} | Total rows pushed: {total_inserted}")
                
            print(f"\nSuccess! All {total_inserted} records pushed to Supabase table '{table_name}'.")
            
        except Exception as e:
            print(f"\nCRITICAL ERROR AT BATCH {i+1}: {e}")
            sys.exit(1)

if __name__ == "__main__":
    FILE_PATH = r"D:\Advanced Customer Churn Prediction\Raw Dataset\customer_churn_1M.csv" 
    TABLE_NAME = "churn_data"
    
    extractor = DataExtraction()
    extractor.push_csv_to_supabase(file_path=FILE_PATH, table_name=TABLE_NAME)