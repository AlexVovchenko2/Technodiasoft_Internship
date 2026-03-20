# mcp/tool.py
from connectors.sqlite import SQLiteConnector
from connectors.csv import CSVConnector
from index.indexer import Indexer
from search.searcher import Searcher
from config import SOURCES


class MCPDataDiscoveryTool:
    def __init__(self):
        self.indexer = Indexer()
        self.searcher = Searcher(self.indexer)
        self.connectors = {}

        for source_id, cfg in SOURCES.items():
            if cfg["type"] == "sqlite":
                self.connectors[source_id] = SQLiteConnector(cfg["path"])
            elif cfg["type"] == "csv":
                self.connectors[source_id] = CSVConnector(cfg["path"])

        print(f"MCPDataDiscoveryTool готов. Источники: {list(self.connectors.keys())}")

    # функции по требованиям

    def listSources(self):
        """listSources() — список всех источников"""
        return list(self.connectors.keys())

    def indexSource(self, sourceId: str):
        """indexSource(sourceId) — индексировать один источник"""
        if sourceId not in self.connectors:
            return {"error": f"Источник {sourceId} не найден"}
        
        connector = self.connectors[sourceId]
        result = self.indexer.index_source(sourceId, connector)
        return result

    def search(self, query: str):
        """search(query) — основной поиск"""
        return self.searcher.search(query)

    def getSchema(self, sourceId: str, path: str):
        """getSchema(sourceId, path) — path = имя таблицы"""
        if sourceId not in self.connectors:
            return {"error": "Источник не найден"}
        
        try:
            return self.connectors[sourceId].get_schema(path)
        except Exception as e:
            return {"error": str(e)}

