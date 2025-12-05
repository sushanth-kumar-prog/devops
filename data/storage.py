import sqlite3
import pandas as pd
import os

class DataStorage:
    def __init__(self, db_path="data/simulation.db"):
        # Ensure directory exists
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Carbon Intensity Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS carbon_intensity (
                timestamp DATETIME,
                carbon_intensity REAL
            )
        ''')
        
        # Telemetry Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS telemetry (
                timestamp DATETIME,
                cpu_usage REAL,
                memory_usage REAL,
                latency_ms REAL
            )
        ''')
        
        # Logs Table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS logs (
                timestamp DATETIME,
                level TEXT,
                message TEXT
            )
        ''')
        
        conn.commit()
        conn.close()

    def save_data(self, table_name, df):
        """Saves a pandas DataFrame to the specified table."""
        conn = sqlite3.connect(self.db_path)
        df.to_sql(table_name, conn, if_exists='append', index=False)
        conn.close()

    def get_latest_data(self, table_name, limit=100):
        """Retrieves the latest N records from a table."""
        conn = sqlite3.connect(self.db_path)
        query = f"SELECT * FROM {table_name} ORDER BY timestamp DESC LIMIT {limit}"
        df = pd.read_sql_query(query, conn)
        conn.close()
        return df

if __name__ == "__main__":
    storage = DataStorage()
    print("Database initialized at:", storage.db_path)
