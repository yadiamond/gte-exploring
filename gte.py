from web3 import Web3
import random

class GTE:
    TOKEN_CONTRACTS = {
        
    }
    
    def __init__(self, private_key, web3):
        self.private_key = private_key
        self.web3 = web3
        self.address = self.web3.eth.account.from_key(private_key = self.private_key).address
        