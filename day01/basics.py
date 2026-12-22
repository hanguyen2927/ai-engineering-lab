def format_vnd(amount: int) -> str:
    ...  # code của bạn

def mask_account(account: str) -> str:
    ...

# ... 8 function còn lại


def main() -> None:
    print(format_vnd(1_250_000))
    print(mask_account("0123456789"))
    # gọi các function còn lại để xem kết quả


if __name__ == "__main__":
    main()