import os
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine
load_dotenv()

url_obj = URL.create(
    drivername="mysql+pymysql",
    host=os.getenv("DB_HOST"),
    password=os.getenv("DB_PASS"),
    username=os.getenv("DB_USER"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
)

engine = create_engine(url_obj, echo=False)
