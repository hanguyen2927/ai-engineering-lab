from .models import Category, total_spent
from .repository import TransactionRepository


class SpendingService:
    def __init__(self, repository: TransactionRepository) -> None:  # constructor
        self._repository: TransactionRepository = repository

    def total_spent(self, *, category: Category | None = None) -> int:
        list_all = self._repository.list_all()
        return total_spent(txs=list_all, category=category)
