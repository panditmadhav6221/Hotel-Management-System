import os
import psycopg2

# Supabase PostgreSQL connection
# Find your connection string in: Supabase Dashboard > Settings > Database > Connection string > URI
SUPABASE_DB_URL = os.environ.get(
    "SUPABASE_DB_URL",
    "postgresql://postgres:Vidushi%40123@db.quluhykzuylcsiqytula.supabase.co:5432/postgres"
)

IMAGE_BASE = r"C:\Users\lenovo\OneDrive\Pictures\hotel mana\hotel images"


def get_connection():
    return psycopg2.connect(SUPABASE_DB_URL)


PRICING = {
    "Luxury":  {"Breakfast": 1500, "Lunch": 1100, "Dinner": 1100},
    "Duplex":  {"Breakfast": 1200, "Lunch": 1100, "Dinner": 1100},
    "Single":  {"Breakfast": 1100, "Lunch": 1100, "Dinner": 1100},
}

TAX_RATE = 0.10
