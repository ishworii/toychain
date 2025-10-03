from blockchain import Blockchain
from block import Block


bc = Blockchain()
bc.add_block(Block(1,["Alice pays bob 10"],bc.get_latest_block().hash))
bc.add_block(Block(2,["Bob pays carol 20"],bc.get_latest_block().hash))

print(bc.validate_chain())

#tamper
bc.chains[1].transactions = ["Alice pays bob 1000"]
print(bc.validate_chain())
