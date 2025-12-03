BASE_URL = "https://quotes.toscrape.com"
SAVE_RAW_HTML = False
OUTPUT_CSV = "data/output.csv"
OUTPUT_JSON = "data/output.json"

# MySQL settings (optional) - you can also use environment variables
MYSQL = {
    "host": "localhost",
    "user": "root",
    "password": "password",
    "database": "webscraper_db",
    "table": "quotes"
}

# MongoDB settings (optional)
MONGO_URI = "mongodb://localhost:27017/"
MONGO_DB = "webscraper_db"
MONGO_COLLECTION = "quotes"
