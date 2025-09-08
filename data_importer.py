from abc import ABC, abstractmethod

class DataImporter(ABC):
    """Abstract base for data importers."""
    @abstractmethod
    def load(self, source: str):
        pass
        