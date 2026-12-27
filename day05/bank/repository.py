from collections.abc import Generator
from contextlib import contextmanager
from typing import Protocol

from .errors import DuplicateTransactionError, TransactionNotFoundError
from .models import Category, Transaction


class TransactionRepository(Protocol):
    def add(self, tx: Transaction) -> None: ...

    def get(self, tx_id: str) -> Transaction: ...

    def list_all(self) -> list[Transaction]: ...

    def find_by_category(self, category: Category) -> list[Transaction]: ...


class InMemoryTransactionRepository:
    def __init__(self) -> None:  # constructor
        self._items: dict[str, Transaction] = {}  # one dict per object

    def add(self, tx: Transaction) -> None:
        if tx.id in self._items:
            raise DuplicateTransactionError(tx.id)
        self._items[tx.id] = tx

    def get(self, tx_id: str) -> Transaction:
        if tx_id not in self._items:
            raise TransactionNotFoundError(tx_id)
        return self._items[tx_id]

    def list_all(self) -> list[Transaction]:
        return list(self._items.values())

    def find_by_category(self, category: Category) -> list[Transaction]:
        list_transaction = self.list_all()
        return [item for item in list_transaction if item.category == category]

    @contextmanager
    def atomic(self) -> Generator[None]:
        snapshot = self._items.copy()
        try:
            yield
        except Exception:
            self._items = snapshot
            raise
