from bank.errors import DuplicateTransactionError, TransactionNotFoundError
from bank.models import Category, parse_transaction, parse_transactions
from bank.repository import InMemoryTransactionRepository
from bank.service import SpendingService
from data import TRANSACTIONS


def main() -> None:
    repo = InMemoryTransactionRepository()
    for tx in parse_transactions(TRANSACTIONS):
        repo.add(tx)
    service = SpendingService(repo)
    t01 = repo.get("t01")
    # repo.get("t03").merchant
    print(repo.get("t03").merchant)  # Landlord

    # repo.get("t99")
    try:
        repo.get("t99")
    except TransactionNotFoundError as e:
        print(e)

    # Add t01 again
    try:
        repo.add(t01)
    except DuplicateTransactionError as e:
        print(e)

    # len(repo.find_by_category(Category.FOOD))
    print(len(repo.find_by_category(Category.FOOD)))

    # service.total_spent()
    print(service.total_spent(category=None))

    # service.total_spent(category=Category.FOOD)
    print(service.total_spent(category=Category.FOOD))

    # repo.list_all().clear() and len(repo.list_all())
    repo.list_all().clear()
    print(len(repo.list_all()))

    other_repo = InMemoryTransactionRepository()

    # 0
    print(len(other_repo.list_all()))

    t11 = parse_transaction(
        {
            "id": "t11",
            "date": "2026-12-22",
            "merchant": "Phuc Long",
            "category": "food",
            "amount": 60_000,
        }
    )

    try:
        with repo.atomic():
            repo.add(t11)
            repo.add(t01)
    except DuplicateTransactionError as e:
        print(e)
    print(len(repo.list_all()))

    try:
        with repo.atomic():
            repo.add(t11)
    except DuplicateTransactionError as e:
        print(e)
    print(len(repo.list_all()))


if __name__ == "__main__":
    main()
