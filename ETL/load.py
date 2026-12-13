from sqlalchemy import create_engine,URL
from pathlib import Path
from dotenv import load_dotenv
import os 

project_root = Path(__file__).resolve().parent.parent
load_dotenv(project_root / ".env")

host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
dbname = os.getenv("DB_NAME")

def load_to_postgres(df, tablename):
  connection_url = URL.create(
      drivername="postgresql+psycopg",
      username=user,
      password=password,
      host=host,
      port=port,
      database=dbname,
  )

  engine = create_engine(connection_url)

  df.to_sql(tablename, engine, if_exists="replace", index=False)

  print(f"Data loaded to table '{tablename}' in database '{dbname}'")
