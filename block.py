import hashlib
import time
import json

class Block:
    def __init__(self,index,transaction,prev_hash):
        self.index = index
        self.timestamp = time.time()
        self.transactions = transaction
        self.prev_hash = prev_hash
        self.nonce = 0
        self.hash = self.calculate_hash()


    def calculate_hash(self):
        block_string = json.dumps({
            "index" : self.index,
            "timestamp" : self.timestamp,
            "transactions" : self.transactions,
            "prev_hash" : self.prev_hash,
            "nonce" : self.nonce
        },sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    def mine(self, difficulty):
        target = "0" * difficulty
        attempts = 0
#        start = time.time()

        while not self.hash.startswith(target):
            self.nonce += 1
            self.hash = self.calculate_hash()
            attempts += 1

        #end = time.time()
        #elapsed = end - start
        #rate = attempts / elapsed if elapsed > 0 else 0
#
        #print(f"Block {self.index} mined!")
        #print(f"  Hash: {self.hash}")
        #print(f"  Nonce: {self.nonce}")
        #print(f"  Attempts: {attempts:,}")
        #print(f"  Time: {elapsed:.2f} seconds")
        #print(f"  Rate: {rate:,.0f} hashes/second")
#
