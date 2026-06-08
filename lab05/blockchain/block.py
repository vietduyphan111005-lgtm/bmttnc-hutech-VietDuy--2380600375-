import hashlib
import time

class Block:
    def __init__(self, index, previous_hash, timestamp, transactions, proof):
        self.index = index
        self.previous_hash = previous_hash
        self.timestamp = timestamp
        self.transactions = transactions
        self.proof = proof
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        # Kết hợp các thuộc tính của block thành một chuỗi duy nhất để mã hóa
        data = str(self.index) + str(self.previous_hash) + str(self.timestamp) + str(self.transactions) + str(self.proof)
        # Sử dụng thuật toán SHA-256 để tạo mã hash
        return hashlib.sha256(data.encode()).hexdigest()