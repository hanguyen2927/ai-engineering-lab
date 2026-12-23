from dataclasses import dataclass, field
from datetime import date
from enum import Enum

from day02.transactions import TRANSACTIONS


class Category(Enum):
    FOOD = "food"
    TRANSPORT = "transport"
    HOUSING = "housing"
    GROCERIES = "groceries"
    SHOPPING = "shopping"
    ENTERTAINMENT = "entertainment"


@dataclass(frozen=True)
class Transaction:
    transaction_date: date
    merchant: str
    amount: int
    category: Category

    def __post_init__(self) -> None:
        if not isinstance(self.amount, int):
            raise TypeError(f"amount must be int, got {self.amount!r}")
        if self.amount <= 0:
            raise ValueError(f"amount must be greater than 0, got {self.amount}")


@dataclass
class Account:
    owner: str
    number: str = field(repr=False)
    transactions: list[Transaction] = field(default_factory=list)


@dataclass(frozen=True)
class AccountSummary:
    count: int
    total: int
    by_category: dict[Category, int]
    biggest: Transaction | None


def parse_transaction(raw: dict) -> Transaction:
    amount = raw["amount"]
    merchant = raw["merchant"]
    category = parse_category(raw["category"])
    if category is None:
        raise ValueError(f"The category {category} is not valid")
    transaction_time = raw["date"]
    split_time = transaction_time.split("-")
    year = int(split_time[0])
    month = int(split_time[1])
    day = int(split_time[2])
    try:
        date_time = date(year, month, day)
    except ValueError as e:
        raise ValueError(f"Invalid date: {year}-{month}-{day}") from e
    return Transaction(
        transaction_date=date_time, merchant=merchant, amount=amount, category=category
    )


def parse_category(value: str) -> Category | None:
    try:
        return Category(value)
    except ValueError:
        return None


def parse_transactions(txs: list[dict]) -> list[Transaction]:
    transactions = []
    for t in txs:
        transactions.append(parse_transaction(t))
    return transactions


def total_spent(txs: list[Transaction], *, category: Category | None = None) -> int:
    amount = 0
    for t in txs:
        if category is None or (t.category == category):
            amount += t.amount
    return amount


def total_by_category(txs: list[Transaction]) -> dict[Category, int]:
    totals = {}
    for t in txs:
        category = t.category
        totals[category] = totals.get(category, 0) + t.amount
    return totals


def biggest_transaction(txs: list[Transaction]) -> Transaction | None:
    if not txs:
        return None
    else:
        return max(txs, key=lambda t: t.amount)


def summarize(account: Account) -> AccountSummary:
    count = len(account.transactions)
    total = total_spent(account.transactions)
    by_category = total_by_category(account.transactions)
    biggest = biggest_transaction(account.transactions)
    return AccountSummary(count, total, by_category, biggest)


def main() -> None:
    txs = parse_transactions(TRANSACTIONS)
    print(
        parse_transaction(
            {
                "date": "2026-11-28",
                "merchant": "Highlands",
                "category": "food",
                "amount": 55_000,
            }
        )
    )
    print(total_spent([]))
    print(total_by_category(txs))
    print(biggest_transaction(txs))
    print(summarize(Account("Ha", "123456789", txs)))


if __name__ == "__main__":
    main()
