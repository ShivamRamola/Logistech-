"""
Database Module: SQL Persistence for Warehouse Operations
"""
import sqlite3
import os
from datetime import datetime
from typing import List, Optional, Dict, Any
from contextlib import contextmanager


class WarehouseDatabase:
    """Manages SQL database operations for warehouse persistence"""
    
    def __init__(self, db_path: str = "warehouse.db"):
        self.db_path = db_path
        self._initialize_database()
    
    @contextmanager
    def get_connection(self):
        """Context manager for database connections with automatic commit/rollback"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
    
    def _initialize_database(self):
        """Initialize database schema if it doesn't exist"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Create BinConfiguration table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS bin_configuration (
                    bin_id INTEGER PRIMARY KEY,
                    capacity REAL NOT NULL,
                    location_code TEXT NOT NULL,
                    occupied_space REAL DEFAULT 0.0
                )
            """)
            
            # Create ShipmentLogs table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS shipment_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tracking_id TEXT NOT NULL,
                    bin_id INTEGER,
                    truck_id TEXT,
                    timestamp DATETIME NOT NULL,
                    status TEXT NOT NULL,
                    package_size REAL,
                    destination TEXT,
                    FOREIGN KEY (bin_id) REFERENCES bin_configuration(bin_id)
                )
            """)
            
            # Create index for faster lookups
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_tracking_id 
                ON shipment_logs(tracking_id)
            """)
            
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_bin_id 
                ON shipment_logs(bin_id)
            """)
            
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_timestamp 
                ON shipment_logs(timestamp)
            """)
    
    def load_bin_configuration(self) -> List[Dict[str, Any]]:
        """
        Load bin configuration from database on startup
        
        Returns:
            List of bin configuration dictionaries
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT bin_id, capacity, location_code, occupied_space FROM bin_configuration")
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
    
    def save_bin_configuration(self, bin_id: int, capacity: float, location_code: str, occupied_space: float = 0.0):
        """
        Save or update bin configuration
        
        Args:
            bin_id: Unique bin identifier
            capacity: Bin capacity
            location_code: Physical location code
            occupied_space: Currently occupied space
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT OR REPLACE INTO bin_configuration 
                (bin_id, capacity, location_code, occupied_space)
                VALUES (?, ?, ?, ?)
            """, (bin_id, capacity, location_code, occupied_space))
    
    def log_shipment(
        self,
        tracking_id: str,
        status: str,
        bin_id: Optional[int] = None,
        truck_id: Optional[str] = None,
        package_size: Optional[float] = None,
        destination: Optional[str] = None
    ):
        """
        Log a shipment event to the database
        
        Args:
            tracking_id: Package tracking ID
            status: Status of the shipment (pending, stored, loaded, shipped)
            bin_id: Optional bin ID where package is stored
            truck_id: Optional truck ID where package is loaded
            package_size: Optional package size
            destination: Optional destination
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO shipment_logs 
                (tracking_id, bin_id, truck_id, timestamp, status, package_size, destination)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                tracking_id,
                bin_id,
                truck_id,
                datetime.now().isoformat(),
                status,
                package_size,
                destination
            ))
    
    def get_shipment_history(self, tracking_id: str) -> List[Dict[str, Any]]:
        """
        Get complete shipment history for a tracking ID
        
        Args:
            tracking_id: Package tracking ID
            
        Returns:
            List of shipment log entries
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM shipment_logs 
                WHERE tracking_id = ? 
                ORDER BY timestamp
            """, (tracking_id,))
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
    
    def update_bin_occupancy(self, bin_id: int, occupied_space: float):
        """
        Update the occupied space for a bin
        
        Args:
            bin_id: Bin identifier
            occupied_space: New occupied space value
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE bin_configuration 
                SET occupied_space = ? 
                WHERE bin_id = ?
            """, (occupied_space, bin_id))
    
    def get_all_shipments(self, status: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Get all shipment logs, optionally filtered by status
        
        Args:
            status: Optional status filter
            
        Returns:
            List of shipment log entries
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            if status:
                cursor.execute("""
                    SELECT * FROM shipment_logs 
                    WHERE status = ? 
                    ORDER BY timestamp DESC
                """, (status,))
            else:
                cursor.execute("""
                    SELECT * FROM shipment_logs 
                    ORDER BY timestamp DESC
                """)
            rows = cursor.fetchall()
            return [dict(row) for row in rows]

