from dotenv import load_dotenv
import os

# load all env variables from .env file
load_dotenv()

# load mysql details
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE")
MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", 3306))

# JWT related configurations
SECRET = os.getenv("SECRET")
ALGORITHM = os.getenv("ALGORITHM", "HS256")