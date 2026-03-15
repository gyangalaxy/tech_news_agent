import os
from dotenv import load_dotenv

load_dotenv()

NEBIUS_API_KEY = os.getenv("NEBIUS_API_KEY")
BASE_URL = "https://api.studio.nebius.ai/v1"
MODEL = "Qwen/Qwen3-30B-A3B"