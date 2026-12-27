from datetime import date

import pytest
from bank.models import (
    Category,
    Transaction,
    biggest_transaction,
    parse_transactions,
    total_spent,
)
from data import TRANSACTIONS


@pytest.fixture
def txs() -> list[Transaction]:
    return parse_transactions(TRANSACTIONS)


def test_total_spent_all(txs: list[Transaction]) -> None:
    assert total_spent(txs) == 8_005_000


def test_total_spent_food(txs: list[Transaction]) -> None:
    assert total_spent(txs, category=Category.FOOD) == 190_000


def test_total_spent_empty() -> None:
    assert total_spent([]) == 0


def test_biggest_transaction_empty() -> None:
    assert biggest_transaction([]) is None


@pytest.mark.parametrize(
    ("amount", "error"),
    [(0, ValueError), (-5, ValueError), ("abc", TypeError)],
)
def test_invalid_amount(amount, error) -> None:
    with pytest.raises(error, match="amount"):
        Transaction(
            id="t01",
            transaction_date=date.fromisoformat("2026-11-30"),
            merchant="Highlands",
            category=Category.FOOD,
            amount=amount,
        )
