import pytest
from bank.errors import DuplicateTransactionError, TransactionNotFoundError
from bank.models import (
    parse_transaction,
    parse_transactions,
)
from bank.repository import InMemoryTransactionRepository
from data import TRANSACTIONS


@pytest.fixture
def repo() -> InMemoryTransactionRepository:
    repo = InMemoryTransactionRepository()
    for tx in parse_transactions(TRANSACTIONS):
        repo.add(tx)
    return repo


def test_get_unknown_id(repo: InMemoryTransactionRepository) -> None:
    with pytest.raises(TransactionNotFoundError, match="t99"):
        repo.get("t99")


def test_add_duplicate(repo: InMemoryTransactionRepository) -> None:
    with pytest.raises(DuplicateTransactionError, match="t01"):
        tx1 = repo.get("t01")
        repo.add(tx1)


def test_atomic_rolls_back(repo: InMemoryTransactionRepository) -> None:
    t11 = parse_transaction(
        {
            "id": "t11",
            "date": "2026-12-22",
            "merchant": "Phuc Long",
            "category": "food",
            "amount": 60_000,
        }
    )
    with pytest.raises(DuplicateTransactionError, match="t01"), repo.atomic():
        tx1 = repo.get("t01")
        repo.add(t11)
        repo.add(tx1)
    assert len(repo.list_all()) == 10
