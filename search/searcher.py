# search/searcher.py
from typing import List, Dict

class Searcher:
    def __init__(self, indexer):
        self.indexer = indexer

    def search(self, query: str) -> List[Dict]:
        if not query:
            return []
        
        query_lower = query.lower().strip()
        results = []

        for source_id, tables in self.indexer.index.items():
            for table_name, data in tables.items():
                match_type = ""
                matched_value = ""
                matched_rows = []          

                # таблица
                if query_lower in table_name.lower():
                    match_type = "table_name"
                    matched_value = table_name

                # колонка
                elif any(query_lower in col.lower() for col in data["columns"]):
                    match_type = "column"
                    matched_value = next(col for col in data["columns"] if query_lower in col.lower())

                # по содержимому строк 
                else:
                    for row in data.get("sample_rows", []):
                        for value in row.values():
                            if str(value).lower().find(query_lower) != -1:
                                matched_rows.append(row)
                                if not match_type:
                                    match_type = "row_content"
                                    matched_value = str(value)
                                break
                    if not matched_rows:
                        continue

                if match_type:
                    results.append({
                        "source": source_id,
                        "table": table_name,
                        "match_type": match_type,
                        "matched_value": matched_value,
                        "matched_rows": matched_rows[:5],      # до 5 строк с совпадением
                        "columns": data["columns"],
                        "score": 100 if match_type == "table_name" else 
                                 80 if match_type == "column" else 60
                    })

        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:20]