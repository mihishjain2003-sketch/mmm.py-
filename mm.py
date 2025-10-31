# stock_news_app.py
# Streamlit app: Stock & Market News (last week) from Google News RSS
# Run: streamlit run stock_news_app.py

import subprocess
import sys

# --- Ensure required libraries are installed ---
required_packages = [
    "streamlit", "feedparser", "pandas", "python-dateutil", "requests"
]

for pkg in required_packages:
    try:
        __import__(pkg if pkg != "python-dateutil" else "dateutil")
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])

# --- Imports after ensuring installation ---
import streamlit as st
import feedparser
import pandas as pd
from datetime import datetime, timedelta, timezone
from dateutil import parser as dateparser
import urllib.parse
import requests
import io

# --- Helper functions ---
def build_google_news_rss_url(query: str):
    """Build a Google News RSS search
