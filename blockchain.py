import hashlib
import json
from time import time

class Blockchain:
    def __init__(self):
        self.chain = []
        # Create the genesis block
        self.create_block(proof=1, previous_hash='0', data="Genesis Block")

    def create_block(self, proof, previous_hash, data):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time(),
            'proof': proof,
            'previous_hash': previous_hash,
            'data': data  # This will store our NPV inputs and result
        }
        self.chain.append(block)
        return block

    def get_previous_block(self):
        return self.chain[-1]

    def hash(self, block):
        encoded_block = json.dumps(block, sort_keys=True).encode()
        return hashlib.sha256(encoded_block).hexdigest()

    @staticmethod
    def calculate_npv(rate, initial_investment, cash_flows):
        total_npv = -initial_investment
        for t, cf in enumerate(cash_flows, start=1):
            total_npv += cf / (1 + rate) ** t
        return round(total_npv, 2)