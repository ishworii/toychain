from blockchain import Blockchain
from block import Block
from transaction import Transaction

bc = Blockchain()

# Alice pays Bob 30
bc.add_transaction(Transaction("Alice", "Bob", 50))
bc.add_transaction(Transaction("Alice", "Bob", 70))

# Mine a block
bc.mine_block("Miner1")

print(bc.balances)
# Alice: 70, Bob: 130, Miner1: 50

