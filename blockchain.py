from block import Block
class Blockchain:
    def __init__(self):
        self.chains = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0,["Genesis Block"],"0")

    def get_latest_block(self):
        return self.chains[-1]

    def add_block(self,new_block):
        new_block.prev_hash = self.get_latest_block().hash
        new_block.hash = new_block.calculate_hash()
        self.chains.append(new_block)
