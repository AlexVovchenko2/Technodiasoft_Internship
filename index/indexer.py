# index/indexer.py
from connectors.base import Connector  
from typing import Dict, List, Any

class Indexer:
    def __init__(self):
        # для хранения проиндексированной информации
        self.index: Dict[str, Dict[str, Dict]] = {}

    def index_source(self, source_id: str, connector: Connector) -> Dict:
        """
        Индексирует один источник данных (SQLite или CSV)
        """
        if source_id in self.index:
            print(f"Источник {source_id} уже проиндексирован")
            return {"status": "already_indexed"}

        print(f"Индексация источника: {source_id}...")

        tables = connector.list_tables()
        self.index[source_id] = {}
        for table_name in tables:
            schema = connector.get_schema(table_name)
            sample = connector.get_sample_rows(table_name, limit=5)
            self.index[source_id][table_name] = {
                "columns": schema.get("columns", []),
                "sample_rows": sample,
                "metadata": {
                    "row_count": schema.get("row_count", 0),
                    "table_type": schema.get("table_type", "table")
                }
            }

        print(f"Проиндексировано таблиц: {len(tables)}")
        return {
            "status": "success",
            "tables_indexed": len(tables)
        }
