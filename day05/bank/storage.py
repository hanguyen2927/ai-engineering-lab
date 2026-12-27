import csv
import json
import logging
from pathlib import Path

from .models import Transaction, parse_transaction, parse_transactions

logger = logging.getLogger(__name__)


def transaction_to_dict(tx: Transaction) -> dict[str, str | int]:
    return {
        "id": tx.id,
        "date": tx.transaction_date.isoformat(),
        "merchant": tx.merchant,
        "amount": tx.amount,
        "category": tx.category.value,
    }


def save_json(txs: list[Transaction], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    transactions = [transaction_to_dict(item) for item in txs]
    text = json.dumps(transactions, ensure_ascii=False, indent=2)
    path.write_text(text, encoding="utf-8")
    logger.info("Saved %d transactions to %s", len(txs), path)


def load_json(path: Path) -> list[Transaction]:
    text = path.read_text(encoding="utf-8")
    loaded = json.loads(text)
    transactions = parse_transactions(loaded)
    logger.info("Loaded %d transactions from %s", len(transactions), path)
    return transactions


def save_csv(txs: list[Transaction], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    transactions = [transaction_to_dict(item) for item in txs]
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["id", "date", "merchant", "amount", "category"]
        )
        writer.writeheader()
        writer.writerows(transactions)
    logger.info("Saved %d transactions to %s", len(txs), path)


def load_csv(path: Path) -> list[Transaction]:
    transactions: list[Transaction] = []
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                amount = int(row["amount"])
                tx = parse_transaction({**row, "amount": amount})
                transactions.append(tx)
            except (ValueError, TypeError) as e:
                logger.warning("Skipped line %d: %s", reader.line_num, e)
        logger.info("Loaded %d transactions from %s", len(transactions), path)
        return transactions
