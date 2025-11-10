from pymongo import MongoClient
from motor.motor_asyncio import AsyncIOMotorClient
import certifi
import os

# Read the Mongo URL from env first (recommended). Fall back to hardcoded if missing.
MONGO_URL = os.getenv(
    "MONGO_URL",
    "mongodb+srv://waleedhassan:waleed1004@ai.fedn8s7.mongodb.net/",
)

# Use the certifi bundle to avoid SSL certificate verify failed errors on some systems.
tls_ca = certifi.where()

try:
    # For synchronous operations
    conn = MongoClient(MONGO_URL, tls=True, tlsCAFile=tls_ca, serverSelectionTimeoutMS=30000)

    # Optionally create an async client if you need it elsewhere in the project
    try:
        async_conn = AsyncIOMotorClient(MONGO_URL, tls=True, tlsCAFile=tls_ca, serverSelectionTimeoutMS=30000)
    except Exception:
        async_conn = None

    # Test the connection; don't crash the whole app on failure, just log it.
    try:
        conn.admin.command("ping")
        print("Successfully connected to MongoDB!")
    except Exception as ping_err:
        print(f"Warning: unable to ping MongoDB at startup: {ping_err}")
        # Keep conn assigned (client will retry later), but do not raise so app can start.
except Exception as e:
    # If the client itself failed to be created (e.g. SSL issues), set conn to None and continue.
    print(f"Error creating MongoDB client: {e}")
    conn = None
    async_conn = None

