import hashlib
import time
import json

class Block:
    def __init__(self,index,transaction,prev_hash):
        self.index = index
        self.timestamp = time.time()
        self.transactions = transaction
        self.prev_hash = prev_hash
        self.hash = self.calculate_hash()


    def calculate_hash(self):
        block_string = json.dumps({
            "index" : self.index,
            "timestamp" : self.timestamp,
            "transactions" : self.transactions,
            "prev_hash" : self.prev_hash,
        },sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()
