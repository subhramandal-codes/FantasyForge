from abc import ABC, abstractmethod


class Repository(ABC):
    """
    Abstract base class that defines the contract for all
    storage repositories.

    Any storage implementation (JSON, SQLite, etc.) must
    implement these methods.
    """

    @abstractmethod
    def load_names(self):
        """
        Load all generated names from storage.
        """
        pass

    @abstractmethod
    def save_names(self, names):
        """
        Save generated names to storage.
        """
        pass