from pathlib import Path

from bank.models import parse_transactions
from bank.storage import load_csv, load_json, save_csv, save_json
from data import TRANSACTIONS


def test_csv_round_trip(tmp_path: Path) -> None:
    txs = parse_transactions(TRANSACTIONS)
    path = tmp_path / "transactions.csv"
    save_csv(txs, path)
    assert load_csv(path) == txs


def test_json_round_trip(tmp_path: Path) -> None:
    txs = parse_transactions(TRANSACTIONS)
    path = tmp_path / "transactions.json"
    save_json(txs, path)
    assert load_json(path) == txs


def test_load_csv_skips_bad_rows(tmp_path: Path) -> None:
    bad_path = tmp_path / "bad.csv"
    bad_path.write_text(
        "id,date,merchant,category,amount\n"
        "t01,2026-11-28,Highlands,food,55000\n"
        "t02,2026-11-30,Grab,transport,abc\n"
        "t03,2026-12-01,Landlord,fod,6500000\n"
        "t04,2026-12-03,WinMart,groceries,320000\n"
        "t05,2026-12-05,Highlands,food\n",
        encoding="utf-8",
    )
    bad_transactions = load_csv(bad_path)
    assert bad_transactions[0].id == "t01"
    assert [tx.id for tx in bad_transactions] == ["t01", "t04"]
