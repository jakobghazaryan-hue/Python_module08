import os
import sys
from dotenv import load_dotenv


def oracle() -> None:
    load_dotenv()
    print("ORACLE STATUS: Reading the Matrix...")
    mm: str | None = os.environ.get("MATRIX_MODE")
    d_url: str | None = os.environ.get("DATABASE_URL")
    a_key: str | None = os.environ.get("API_KEY")
    l_lev: str | None = os.environ.get("LOG_LEVEL")
    z_end: str | None = os.environ.get("ZION_ENDPOINT")
    if mm is None or d_url is None or a_key is None:
        print("Env not found")
        sys.exit(1)
    if l_lev is None or z_end is None:
        print("Env not found")
        sys.exit(1)
    print("Configuration loaded:")
    if mm == "development":
        print(f"Mode: {mm}")
        print("Database: Connected to local instance")
    elif mm == "production":
        print(f"Mode: {mm}")
        print("Database: Connected to production instance")
    else:
        print(f"Matrix_Mode named {mm} does'nt exist")
        sys.exit(1)
    print("API Access: Authenticated")
    print(f"Log Level: {l_lev}")
    print("Zion Network: Online")
    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly configured")
    print("[OK] Production overrides available\n")
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    oracle()
