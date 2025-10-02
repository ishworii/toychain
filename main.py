from blockchain import Blockchain
from block import Block


bc = Blockchain()
bc.add_block(Block(1,["Alice pays bob 10"],bc.get_latest_block().hash))
bc.add_block(Block(2,["Bob pays carol 20"],bc.get_latest_block().hash))

for block in bc.chains:
    print(block.index,block.transactions,block.hash[:20],"prev: ",block.prev_hash[:20])
