"""
Central configuration for BookVerse.
Every path and constant is defined here.
"""

from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv()

# -------------------------
# Project Root Directory
# -------------------------

ROOT_DIR = Path(__file__).resolve().parent.parent

# -------------------------
# Data Directories
# -------------------------

DATA_DIR = ROOT_DIR / "data"

RAW_DATA_DIR = DATA_DIR / "raw"

INTERIM_DATA_DIR = DATA_DIR / "interim"

PROCESSED_DATA_DIR = DATA_DIR / "processed"

# -------------------------
# Raw Dataset Files
# -------------------------

# Goodbooks Dataset
BOOKS_GOODBOOKS_FILE = RAW_DATA_DIR / "books_master_final.csv"
TAGS_FILE = RAW_DATA_DIR / "tags_master.csv"
TAGS_DETAILED_FILE = RAW_DATA_DIR / "tags_master_detailed.csv"
ANALYTICS_REFERENCE_FILE = RAW_DATA_DIR / "analytics_master.csv"

# Book-Crossing Dataset
BOOKS_BOOKCROSSING_FILE = RAW_DATA_DIR / "books_master_v1.csv"
USERS_FILE = RAW_DATA_DIR / "users_master.csv"
RATINGS_FILE = RAW_DATA_DIR / "ratings_master.csv"

# -------------------------
# Rating Scale Constants
# -------------------------

GOODBOOKS_RATING_RANGE = (1, 5)

BOOKCROSSING_RATING_RANGE = (0, 10)

BOOKCROSSING_IMPLICIT_VALUE = 0

# -------------------------
# MongoDB Configuration
# -------------------------

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")

MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "BookVerse")


# -------------------------
# Reproducibility
# -------------------------

RANDOM_SEED = 42


