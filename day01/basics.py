import itertools
from decimal import ROUND_HALF_UP, Decimal


def format_vnd(amount: int) -> str:
    value = int(Decimal(str(amount)).quantize(Decimal(1), rounding=ROUND_HALF_UP))
    return f"{value:,}" + " VNĐ"


def mask_account(account: str) -> str:
    if len(account) <= 4:
        return "*" * len(account)
    return "*" * (len(account) - 4) + account[-4:]


def fizzbuzz(n: int) -> list[str]:
    names: list[str] = []
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            names.append("FizzBuzz")
            continue
        if i % 3 == 0:
            names.append("Fizz")
            continue
        if i % 5 == 0:
            names.append("Buzz")
            continue
        names.append(str(i))
    return names


def format_balance(balance: int | None) -> str:
    if balance is None:
        return "Loading..."
    return format_vnd(balance)


def sum_amounts(amounts: list[int]) -> bool:
    total = 0
    for amount in amounts:
        total += amount
    sum_value = sum(amounts)
    return total == sum_value


def split_bill(total: int, people: int) -> tuple[int, int]:
    if people <= 0:
        raise ValueError("Số người chia phải khác 0")
    everyone = total // people
    remainder = total % people
    first_one = everyone + remainder
    return first_one, everyone


def compound_interest(principal: Decimal, annual_rate: Decimal, months: int) -> Decimal:
    return (principal * (1 + annual_rate / 12) ** months).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )


def parse_date(date: str) -> tuple[int, int, int]:
    split = date.split("-")
    return int(split[0]), int(split[1]), int(split[2])


def clean_merchant(merchant: str) -> str:
    return merchant.strip().title()


def is_valid_pin(pin: str) -> bool:
    if not pin.isdigit():
        return False
    if not pin.isascii():
        return False
    if len(pin) != 6:
        return False
    if len(set(pin)) == 1:
        return False
    return not is_sequential(pin)


def is_sequential(s: str) -> bool:
    if len(s) < 2:
        return False
    diffs = {ord(b) - ord(a) for a, b in itertools.pairwise(s)}
    return diffs == {1} or diffs == {-1}


def main() -> None:
    print(format_vnd(0))
    print(mask_account("012"))
    print(format_balance(3885485))
    print(fizzbuzz(15))
    print(sum_amounts([1, 2, 3]))
    bill = split_bill(10000, 3)
    print(f"first one: {bill[0]}, others: {bill[1]}")
    print(compound_interest(Decimal(1000000), Decimal("0.06"), 12))
    print(parse_date("2026-12-21"))
    print(clean_merchant("  highlands COFFEE "))
    print(is_valid_pin("123456"))


if __name__ == "__main__":
    main()
