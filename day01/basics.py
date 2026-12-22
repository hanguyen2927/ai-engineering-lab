from decimal import ROUND_HALF_UP, Decimal


def format_vnd(amount: int) -> str:
    value = int(Decimal(str(amount)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    return f"{value:,}" + " VNĐ"

def mask_account(account: str) -> str:
    return "*" * (len(account) - 4) + account[-4:]

def fizzbuzz(n: int) -> None:
    for i in range(1, n +1):
        print(i)

    

def format_balance(balance: int | None) -> str:
    if balance is None: 
        return "Loading..."
    return format_vnd(balance)

def sum_amounts(amounts: list[int]) -> None:
    total = 0
    for amount in amounts:
        total += amount
    sum_value = sum(amounts)
    if total == sum_value:
        print("True")
    else:
        print ("False")

def split_bill(total: int, people: int) -> None:
    everyone = total//people
    remainder = total%people
    first_one = everyone + remainder
    print(f"first one: {first_one}, others: {everyone}")

def compound_interest(principal: Decimal, annual_rate: Decimal, months: int) -> Decimal:
    return (principal * (1 + annual_rate / 12) ** months).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def parse_date(date: str) -> list[int, int, int]:
    split = date.split("-")
    return tuple[int(split[0]), int(split[1]), int(split[2])]

def clean_merchant(merchant: str) -> str:
    return merchant.strip().title()

def is_valid_pin(pin: str) -> bool:
    if len(pin) != 6:
        return False
    if len(set(pin)) == 1:
        return False
    return not is_sequential(pin)

def is_sequential(s: str) -> bool:
    if len(s) < 2:
        return False
    diffs = {ord(b) - ord(a) for a, b in zip(s, s[1:])}
    return diffs == {1} or diffs == {-1}

def main() -> None:
    # print(format_vnd(0))
    # print(mask_account("0123456789"))
    # print(format_balance(3885485))
    # fizzbuzz(3)
    # sum_amounts([1,2,3])
    # split_bill(10000, 3)
    # print(compound_interest(Decimal("1000000"), Decimal("0.06"), 12))
    # print(parse_date("2026-12-21"))
    # print(clean_merchant("  highlands COFFEE "))
    print(is_valid_pin("123456"))


if __name__ == "__main__":
    main()