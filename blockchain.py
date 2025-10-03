from block import Block
from transaction import Transaction
class Blockchain:
    def __init__(self):
        self.chains = [self.create_genesis_block()]
        self.difficulty = 5
        self.pending = []
        self.balances = {"Alice" : 100, "Bob" : 100,"Miner" : 0}
    
    def add_transaction(self,tx : Transaction):
        if tx.sender != "network":
            pending_spent = sum(t.amount for t in self.pending if t.sender == tx.sender) 
            available = self.balances.get(tx.sender,0) - pending_spent
            if available < tx.amount:
                print(f"Rejected {tx.sender} tries to send {tx.amount} but only {available} left after pending.")
                return False
        self.pending.append(tx)
        return True

    def create_genesis_block(self):
        return Block(0,["Genesis Block"],"0")

    def get_latest_block(self):
        return self.chains[-1]

    def add_block(self,new_block):
        new_block.prev_hash = self.get_latest_block().hash
        new_block.mine_block(self.difficulty)
        self.chains.append(new_block)

    def validate_chain(self):
        for i in range(1,len(self.chains)):
            current = self.chains[i]
            prev = self.chains[i - 1]
            if current.hash != current.calculate_hash():
                return False,f"Block {i} has invalid hash"

            if current.prev_hash != prev.hash:
                return False,f"Block {i} prev_hash mismatch"

            if current.index != prev.index + 1:
                return False,f"Block {i} index error"

        return True,"all good"

    def mine_block(self,miner_address):
        reward_tx = Transaction("network",miner_address,50)
        self.pending.append(reward_tx)

        block = Block(len(self.chains),[tx.to_dict() for tx in self.pending],self.get_latest_block().hash)
        block.mine(self.difficulty)
        self._update_balances([tx.to_dict() for tx in self.pending])
        self.pending = []
        print(f"Block {block.index} mined and balance updated.")

    def _update_balances(self,transactions):
        for tx in transactions:
            sender = tx["sender"]
            recipient = tx["recipient"]
            amount = tx["amount"]

            if sender != "network":
                self.balances[sender] = self.balances.get(sender,0) - amount

            self.balances[recipient] = self.balances.get(recipient,0) + amount

