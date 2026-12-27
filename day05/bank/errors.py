class BankError(Exception):
    """Base class for all errors in this app."""


class TransactionNotFoundError(BankError):
    def __init__(self, tx_id: str) -> None:
        super().__init__(f"transaction with id {tx_id!r} not found")
        self.tx_id = tx_id


class DuplicateTransactionError(BankError):
    def __init__(self, tx_id: str) -> None:
        super().__init__(f"transaction with id {tx_id!r} is duplicate")
        self.tx_id = tx_id
