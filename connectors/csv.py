# connectors/csv.py
import os
import pandas as pd
from typing import List, Dict, Any
from connectors.base import Connector


class CSVConnector(Connector):
    def __init__(self, path: str):
        self.folder_path = path
        self._cache = {}  
        self._ensure_folder_exists()
        print(f"CSVConnector готов: папка {self.folder_path}")

    def _ensure_folder_exists(self):
        os.makedirs(self.folder_path, exist_ok=True)

    def _load_csv(self, filename: str) -> pd.DataFrame:
        """Загружает CSV и кэширует его"""
        if filename in self._cache:
            return self._cache[filename]
        
        filepath = os.path.join(self.folder_path, filename)
        df = pd.read_csv(filepath, low_memory=False)
        self._cache[filename] = df
        return df

    def list_tables(self) -> List[str]:
        """Каждый .csv файл = таблица"""
        tables = []
        for file in os.listdir(self.folder_path):
            if file.lower().endswith('.csv'):
                table_name = file[:-4]  
                tables.append(table_name)
        return sorted(tables)

    def get_schema(self, table_name: str) -> Dict[str, Any]:
        """Колонки + примерное количество строк"""
        filename = table_name + '.csv'
        df = self._load_csv(filename)
        
        return {
            "columns": list(df.columns),
            "row_count": len(df),
            "table_type": "csv"
        }

    def get_sample_rows(self, table_name: str, limit: int = 5) -> List[Dict]:
        filename = table_name + '.csv'
        df = self._load_csv(filename)
        return df.head(limit).to_dict('records')

