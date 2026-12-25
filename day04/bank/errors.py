class BankError(Exception):
    """Base class for all errors in this app."""


class TransactionNotFoundError(BankError):
    def __init__(self, tx_id: str) -> None:
        super().__init__(f"transaction with id ending {tx_id[-4:]} not found")
        self.txId = tx_id


class DuplicateTransactionError(BankError):
    def __init__(self, tx_id: str) -> None:
        super().__init__(f"transaction with id ending {tx_id[-4:]} is duplicate")
        self.txId = tx_id
