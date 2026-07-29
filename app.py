import os
from dotenv import load_dotenv

load_dotenv()

from src.agentic_ai.main import load_agentic_app

if __name__ == '__main__':
    load_agentic_app()