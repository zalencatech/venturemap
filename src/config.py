

import os
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:                      # python-dotenv is optional: the defaults below also work without it
    load_dotenv = None

# ---------------------------------------------------------------- paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
REPORTS_DIR = PROJECT_ROOT / "reports"
FRONTEND_JSON_PATH = PROJECT_ROOT / "frontend" / "public" / "data" / "venturemap.json"

# ---------------------------------------------------------------- settings from .env
# API settings are read from a local .env file (never committed to Git, see .env.example).
# The World Bank API is open and needs no key, so .env holds the API address instead.
# If a source that needs a key is added later, the key goes into .env in the same way.
if load_dotenv is not None:
    load_dotenv(PROJECT_ROOT / ".env")

# ---------------------------------------------------------------- API
API_BASE_URL = os.getenv("WORLD_BANK_API_URL", "https://api.worldbank.org/v2")
SOURCE_NAME = "World Bank World Development Indicators (WDI) API"
SOURCE_URL = API_BASE_URL + "/"

REQUEST_TIMEOUT_SECONDS = 30   # give up on one request after 30 s
MAX_RETRIES = 3                # try each request up to 3 times
RETRY_WAIT_SECONDS = 2         # wait between attempts
PER_PAGE = 1000                # records per API page (the API default is only 50)

# ---------------------------------------------------------------- period
START_YEAR = 2015
END_YEAR = 2024

# ---------------------------------------------------------------- countries
# ISO-3 codes of 25 countries from different regions and income levels.
# The country names are NOT typed here: they come from the API response.
COUNTRY_CODES = [
    "USA", "CAN", "MEX", "BRA", "ARG",
    "GBR", "DEU", "FRA", "NLD", "TUR",
    "SAU", "ARE", "EGY", "NGA", "ZAF",
    "IND", "PAK", "BGD", "CHN", "JPN",
    "KOR", "IDN", "VNM", "SGP", "AUS",
]

# ---------------------------------------------------------------- indicators
# key = column name used everywhere in the project
# code = official World Bank indicator code
INDICATORS = {
    "gdp_growth_pct": {
        "code": "NY.GDP.MKTP.KD.ZG",
        "label": "GDP growth",
        "unit": "% per year",
    },
    "inflation_pct": {
        "code": "FP.CPI.TOTL.ZG",
        "label": "Inflation (consumer prices)",
        "unit": "% per year",
    },
    "gdp_per_capita_usd": {
        "code": "NY.GDP.PCAP.CD",
        "label": "GDP per capita",
        "unit": "current US$",
    },
    "internet_users_pct": {
        "code": "IT.NET.USER.ZS",
        "label": "Internet users",
        "unit": "% of population",
    },
}

INDICATOR_FIELDS = list(INDICATORS)                       # the 4 value columns
KEY_COLUMNS = ["country_code", "year"]                    # identifies one row
FINAL_COLUMNS = ["country_code", "country_name", "year"] + INDICATOR_FIELDS

# ---------------------------------------------------------------- file names
DB_FILE_NAME = "venturemap.db"
CSV_FILE_NAME = "venturemap_clean.csv"
JSON_FILE_NAME = "venturemap.json"
