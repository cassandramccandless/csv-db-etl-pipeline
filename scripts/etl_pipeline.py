#Import libraries for ETL pipeline
import pandas as pd
from sqlalchemy import create_engine
import logging
from pathlib import Path

#Logging to track pipeline at each stage
logging.basicConfig(
        filename='../logs/pipeline.log',
        level=logging.INFO,
        format='%asctime)s - %(levelname)s - %(message)s'
)

#Extract data from a CSV file
def extract_data(file_path):
    df = pd.read_csv(file_path)
    logging.info("Data extracted successfully")
    return df

#Transforms data by removing duplicates, filling missing values as 0, and converting order_date into a datetime value
def transform_data(df):
    df = df.drop_duplicates()
    df['amount'] = df['amount'].fillna(0)
    df['order_date'] = pd.to_datetime(df['order_date'])
    logging.info("Data transformed successfully")
    return df

#Define the loading function and accepts a transformed pandas DataFrame
def load_data(df):
    engine = create_engine("postgresql+psycopg://cassandramccandless@localhost:5432/data_projects")
    df.to_sql('sales', engine, if_exists='append', index=False)
    logging.info("Data loaded successfully")

def run_pipeline():
    file_path = Path(__file__).resolve().parent.parent / "data" / "sales_data.csv"
    df = extract_data(file_path)
    df = transform_data(df)
    load_data(df)
    logging.info("Pipeline executed successfully")

if __name__ == "__main__":
    run_pipeline()

