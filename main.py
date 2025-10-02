from block import Block

genesis = Block(0,["first block"],"0")
block1 = Block(1,["send 10 coins"],genesis.hash)
print(genesis.hash)
print(block1.hash)
