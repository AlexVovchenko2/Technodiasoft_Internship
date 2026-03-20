# connectors/sqlite.py
import sqlite3
from typing import List, Dict, Any
from connectors.base import Connector
from contextlib import contextmanager


class SQLiteConnector(Connector):
    def __init__(self, path: str):
        self.db_path = path
        self._ensure_db_exists()
        print(f"SQLite подключён: {self.db_path}")

    def _ensure_db_exists(self):
        """Создаёт папку data и базу, если их нет"""
        import os
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        if not os.path.exists(self.db_path):
            conn = sqlite3.connect(self.db_path)
            conn.close()

    @contextmanager
    def _get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # чтобы возвращались словари
        try:
            yield conn
        finally:
            conn.close()

    def list_tables(self) -> List[str]:
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';")
            return [row[0] for row in cur.fetchall()]

    def get_schema(self, table_name: str) -> Dict[str, Any]:
        with self._get_connection() as conn:
            cur = conn.cursor()
            
            # Колонки
            cur.execute(f"PRAGMA table_info({table_name});")
            columns = [row[1] for row in cur.fetchall()]  # row[1] = column name
            
            # строки
            cur.execute(f"SELECT COUNT(*) FROM {table_name};")
            row_count = cur.fetchone()[0]

            return {
                "columns": columns,
                "row_count": row_count,
                "table_type": "table"
            }

    def get_sample_rows(self, table_name: str, limit: int = 5) -> List[Dict]:
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute(f"SELECT * FROM {table_name} LIMIT {limit};")
            rows = cur.fetchall()
            return [dict(row) for row in rows]  
        
