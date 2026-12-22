TRANSACTIONS = [
    {
        "date": "2026-11-28",
        "merchant": "Highlands",
        "category": "food",
        "amount": 55_000,
    },
    {
        "date": "2026-11-30",
        "merchant": "Grab",
        "category": "transport",
        "amount": 42_000,
    },
    {
        "date": "2026-12-01",
        "merchant": "Landlord",
        "category": "housing",
        "amount": 6_500_000,
    },
    {
        "date": "2026-12-03",
        "merchant": "WinMart",
        "category": "groceries",
        "amount": 320_000,
    },
    {
        "date": "2026-12-05",
        "merchant": "Highlands",
        "category": "food",
        "amount": 65_000,
    },
    {
        "date": "2026-12-08",
        "merchant": "Shopee",
        "category": "shopping",
        "amount": 450_000,
    },
    {
        "date": "2026-12-10",
        "merchant": "Grab",
        "category": "transport",
        "amount": 78_000,
    },
    {"date": "2026-12-12", "merchant": "Pho 24", "category": "food", "amount": 70_000},
    {
        "date": "2026-12-15",
        "merchant": "WinMart",
        "category": "groceries",
        "amount": 185_000,
    },
    {
        "date": "2026-12-20",
        "merchant": "CGV",
        "category": "entertainment",
        "amount": 240_000,
    },
]


def total_by_factor(txs: list[dict], factor: str):
    totals = {}
    for t in txs:
        totals[t[factor]] = totals.get(t[factor], 0) + t["amount"]
    return totals


def total_by_category(txs: list[dict]):
    return total_by_factor(txs, "category")


def top_merchants(txs: list[dict], n: int = 5) -> list[tuple[str, int]]:
    totals = total_by_factor(txs, "merchant")
    return sorted(totals.items(), key=lambda item: item[1], reverse=True)[:n]


def filter_by_date(txs: list[dict], start: str, end: str) -> list[dict]:
    return [t for t in txs if start <= t["date"] <= end]


def unique_categories(txs: list[dict]) -> set[str]:
    list_categories = [t["category"] for t in txs]
    return set(list_categories)


def total_by_month(txs: list[dict]) -> dict[tuple[int, int], int]:
    totals = {}
    for t in txs:
        key = parse_date(t["date"])
        totals[key] = totals.get(key, 0) + t["amount"]
    return totals


def parse_date(date: str) -> tuple[int, int]:
    split = date.split("-")
    return int(split[0]), int(split[1])


def last_transactions(txs: list[dict], n: int) -> list[dict]:
    if n == 0:
        return []
    return txs[-n:]


def main() -> None:
    print(total_by_category(TRANSACTIONS))
    print(top_merchants(TRANSACTIONS, 2))
    print(filter_by_date(TRANSACTIONS, "2026-12-10", "2026-12-21"))
    print(unique_categories(TRANSACTIONS))
    print(total_by_month(TRANSACTIONS))
    print(last_transactions(TRANSACTIONS, 2))


if __name__ == "__main__":
    main()
