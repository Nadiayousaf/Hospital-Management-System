import sys
import urllib
from sqlalchemy import create_engine

# ---------------- SQL SERVER DETAILS ----------------
SERVER = r"DESKTOP-0KR1EVK\SQLEXPRESS"  # aapka server name
DATABASE = "hospitalmanagement"
DRIVER = "ODBC Driver 17 for SQL Server"  # exact name from ODBC Admin

# ---------------- Python Architecture Check ----------------
print(f"Python Architecture: {sys.maxsize > 2**32 and '64-bit' or '32-bit'}")

# ---------------- CONNECTION STRING ----------------
params = urllib.parse.quote_plus(
    f"DRIVER={{{DRIVER}}};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    f"Trusted_Connection=yes;"
    f"TrustServerCertificate=yes;"
)

CONNECTION_STRING = f"mssql+pyodbc:///?odbc_connect={params}"

# ---------------- TEST CONNECTION ----------------
try:
    engine = create_engine(CONNECTION_STRING)
    with engine.connect() as conn:
        result = conn.execute("SELECT 1")
        print("✅ Connection successful:", result.fetchone())
except Exception as e:
    print("❌ Connection failed:", e)
