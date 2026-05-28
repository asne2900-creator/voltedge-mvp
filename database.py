import os
from supabase import create_client
from dotenv import load_dotenv

# Henter dine nøgler fra .env filen
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# Opretter forbindelse til Supabase
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
