from abc import ABC, abstractmethod

class DataExporter(ABC):
    """Abstract base for data exporters."""
    @abstractmethod
    def save(self, data, filepath: str):
        pass
