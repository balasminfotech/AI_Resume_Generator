import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

MODEL_NAME = "gemini-flash-lite-latest"

OUTPUT_FOLDER = "output"

LOG_FILE = "app.log"