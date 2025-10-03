from block import Block
class Blockchain:
    def __init__(self):
        self.chains = [self.create_genesis_block()]
        self.difficulty = 6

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
