from blockchain import Blockchain
from block import Block


bc = Blockchain()
bc.add_block(Block(1, ["Alice pays Bob 10"], bc.get_latest_block().hash))
bc.add_block(Block(2, ["Bob pays Carol 5"], bc.get_latest_block().hash))

for b in bc.chains:
    print(b.index, b.hash[:15], "prev:", b.prev_hash[:15])
