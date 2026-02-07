import sqlite3
import pandas as pd
import logging
import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
logger = logging.getLogger(__name__)

# Setup a local SQLite DB
DB_PATH = os.getenv("DATABASE_URL", "sqlite:///inventory.db")
engine = create_engine(DB_PATH)

def init_db():
    """Initializes the mock database with sample supply chain data."""
    try:
        # Sample Data matching the "High Voltage Capacitor" scenario
        data = {
            "sku": ["CAP-HV-500", "RES-10K-001", "CAP-LV-200", "IND-100-002", "CONN-USB-C"],
            "name": [
                "High-Voltage Capacitor Type A",
                "Resistor 10k Ohm",
                "Low-Voltage Capacitor",
                "Inductor 100µH",
                "USB-C Connector"
            ],
            "stock_level": [150, 5000, 0, 320, 1200],
            "location": [
                "Warehouse A, Row 3",
                "Warehouse B, Bin 12",
                "None",
                "Warehouse A, Row 5",
                "Warehouse C, Bin 8"
            ],
            "specs_summary": [
                "500V, 10uF, ISO 2024 Compliant",
                "10k Ohm, 5%",
                "200V, 47uF",
                "100µH, 5% tolerance",
                "USB 3.1, 24-pin"
            ]
        }
        
        df = pd.DataFrame(data)
        df.to_sql("inventory", engine, if_exists="replace", index=False)
        logger.info("✅ Mock Inventory DB Initialized with sample data.")
    except Exception as e:
        logger.error(f"Error initializing database: {e}")
        raise

def query_inventory(sku_or_name: str) -> str:
    """
    Query the inventory database using SQL with fuzzy search.
    
    Args:
        sku_or_name: SKU code or part name to search for
        
    Returns:
        str: Formatted inventory search results
    """
    try:
        if not sku_or_name or not sku_or_name.strip():
            return "❌ Please provide a SKU or part name to search."
        
        with engine.connect() as conn:
            # Fuzzy search for MVP
            query = text(
                "SELECT sku, name, stock_level, location, specs_summary "
                "FROM inventory WHERE sku LIKE :q OR name LIKE :q"
            )
            result = conn.execute(query, {"q": f"%{sku_or_name}%"}).fetchall()
            
            if not result:
                return f"❌ No matching items found in Inventory DB for '{sku_or_name}'."
            
            # Format result as string for the LLM
            response = "📦 **Inventory Search Results:**\n"
            for row in result:
                sku, name, stock, location, specs = row
                status = "✅ IN STOCK" if stock > 0 else "❌ OUT OF STOCK"
                response += (
                    f"\n• **SKU:** {sku}\n"
                    f"  **Name:** {name}\n"
                    f"  **Stock:** {stock} units [{status}]\n"
                    f"  **Location:** {location}\n"
                    f"  **Specs:** {specs}\n"
                )
            return response
    
    except Exception as e:
        logger.error(f"Error querying inventory: {e}")
        return f"❌ Database error: {str(e)}"

if __name__ == "__main__":
    init_db()