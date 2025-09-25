from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get absolute path for the current file
CURR_DIR = Path(__file__).resolve().parent
ROOT_DIR = CURR_DIR.parent

SCHEMA_PROMPT = """
Table schema for the {db_name} dataset:
{schema}


Translate the following natural language query to SQL.
- Only use table names and column names that are in the schema
- Only returns columns that are explicitely being asked in the prompt. 
- Do not return intermediate columns.


--------------------------
{human_query}"
"""
