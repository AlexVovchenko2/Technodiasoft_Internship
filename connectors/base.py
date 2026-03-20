from abc import ABC, abstractmethod
from typing import Dict, List, Any

# абстрактный класс
class Connector(ABC):
    @abstractmethod
    def list_tables(self) -> List[str]:
        pass

    @abstractmethod
    def get_schema(self, table_name: str) -> Dict:
        pass

    @abstractmethod
    def get_sample_rows(self, table_name: str, limit: int = 5) -> List[Dict]:
        pass