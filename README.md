# In-Memory Database with Transaction Support

## How to Run

1. Ensure python is installed on your system
2. Run the test file: `python testing.py` (no need for venv since no dependencies needed to run anything)
3. If all tests pass, you should see "All test cases passed!" printed to the console (used the same expectations listed from the document)

## Suggestions for Future Assignment Improvements

To make this an official assignment, the instructions should specify expected exception types (likw TransactionError) rather than generic exceptions, which would encourage better error handling practices. The assignment could be enhanced by adding a delete(key) method and requiring students to handle nested transaction scenarios or implement transaction isolation levels. Grading would be more effective with an automated test suite that students run locally, providing immediate feedback on edge cases like handling None values, empty string keys, or concurrent modification attempts. Finally, including a performance requirement (e.g., O(1) for get/put operations) would help students consider data structure efficiency and scalability.