class InMemoryDB:
    def __init__(self):
        self.main_store = {}
        self.transaction_store = {}
        self.in_transaction = False

    def get(self, key):
        return self.main_store.get(key)

    def put(self, key, val):
        if not self.in_transaction:
            raise Exception("Transaction not in progress")
        self.transaction_store[key] = val

    def begin_transaction(self):
        if self.in_transaction:
            raise Exception("Transaction already in progress")
        self.in_transaction = True
        self.transaction_store = {}

    def commit(self):
        if not self.in_transaction:
            raise Exception("No open transaction")
        self.main_store.update(self.transaction_store)
        self.in_transaction = False
        self.transaction_store = {}

    def rollback(self):
        if not self.in_transaction:
            raise Exception("No open transaction")
        self.in_transaction = False
        self.transaction_store = {}