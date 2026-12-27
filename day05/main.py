import logging
from pathlib import Path

from bank.models import parse_transactions
from bank.storage import load_csv, load_json, save_csv, save_json
from data import TRANSACTIONS


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    OUTPUT_DIR = Path(__file__).parent / "output"

    #  for json
    json_path = OUTPUT_DIR / "transactions.json"
    save_json(parse_transactions(TRANSACTIONS), json_path)
    transactions_from_json = load_json(json_path)
    print(len(transactions_from_json))

    #  for csv
    csv_path = OUTPUT_DIR / "transactions.csv"
    save_csv(parse_transactions(TRANSACTIONS), csv_path)
    transactions_from_csv = load_csv(csv_path)
    print(len(transactions_from_csv))

    bad_path = OUTPUT_DIR / "bad.csv"
    bad_path.write_text(
        "id,date,merchant,category,amount\n"
        "t01,2026-11-28,Highlands,food,55000\n"
        "t02,2026-11-30,Grab,transport,abc\n"
        "t03,2026-12-01,Landlord,fod,6500000\n",
        encoding="utf-8",
    )
    bad_transactions = load_csv(bad_path)
    print(len(bad_transactions))


if __name__ == "__main__":
    main()
