from in_memory_db import InMemoryDB

# Create an instance of InMemoryDB
inmemoryDB = InMemoryDB()

assert inmemoryDB.get("A") is None

try:
    inmemoryDB.put("A", 5)
    assert False
except Exception:
    pass

# starts a new transaction
inmemoryDB.begin_transaction()

# set's value of A to 5, but it's not committed yet
inmemoryDB.put("A", 5)

assert inmemoryDB.get("A") is None

# update A's value to 6 within the transaction
inmemoryDB.put("A", 6)

# commits the open transaction
inmemoryDB.commit()

assert inmemoryDB.get("A") == 6

try:
    inmemoryDB.commit()
    assert False
except Exception:
    pass

try:
    inmemoryDB.rollback()
    assert False
except Exception:
    pass

assert inmemoryDB.get("B") is None
# starts a new transaction
inmemoryDB.begin_transaction()

# Set key B's value to 10 within the transaction
inmemoryDB.put("B", 10)

# Rollback the transaction - revert any changes made to B
inmemoryDB.rollback()

assert inmemoryDB.get("B") is None

print("All test cases passed!")