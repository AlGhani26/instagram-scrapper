from dotenv import load_dotenv
import os

load_dotenv()

USERNAME = os.getenv("INSTAGRAM_USERNAME")
PASSWORD = os.getenv("INSTAGRAM_PASSWORD")
HEADLESS = os.getenv("HEADLESS", "True").lower() in ("true", "1", "yes")
