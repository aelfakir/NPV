import hashlib
import json
from time import time

class Blockchain:
    def __init__(self):
        self.chain = []
        # Genesis block: The starting point of any blockchain
        self.create_block(proof=1, previous_hash='0', data="Genesis Block")

    def create_block(self, proof, previous_hash, data):
        """Creates a new block and adds it to the chain."""
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time(),
            'proof': proof,
            'previous_hash': previous_hash,
            'data': data,
            'hash': '' # Placeholder to be filled next
        }
        
        # We calculate the hash of the block dictionary
        block['hash'] = self.hash(block)
        self.chain.append(block)
        return block

    def get_previous_block(self):
        return self.chain[-1]

    def hash(self, block):
        """Creates a SHA-256 hash of a Block."""
        # We sort the keys to ensure the JSON string is always identical for the same data
        encoded_block = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(encoded_block).hexdigest()

    @staticmethod
    def calculate_npv(rate, initial_investment, cash_flows):
        """Standard NPV Calculation: -C0 + sum(Ct / (1+r)^t)"""
        total_npv = -initial_investment
        for t, cf in enumerate(cash_flows, start=1):
            total_npv += cf / (1 + rate) ** t
        return round(total_npv, 2)

    def is_chain_valid(self):
        """Checks if the chain is secure by verifying hashes."""
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i-1]
            
            # Check if the block's recorded previous_hash matches the actual hash of the previous block
            if current['previous_hash'] != previous['hash']:
                return False
        return True
