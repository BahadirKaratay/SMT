import hashlib

def hash_it(data):
    return hashlib.sha3_256(data.encode()).hexdigest()

Empty = hashlib.sha3_256(b"").hexdigest()
Depth = 8

class SMT:
    def __init__(self):
        self.store = {}
        self.root = self.compute_root()

    def insert(self, index, value):
        self.store[index] = hash_it(value)

    def get(self, index):
        return self.store.get(index, Empty)
    
    def compute_root(self):
        hashes = []
        for i in range(256):
            hashes.append(self.get(i))
        while len(hashes) > 1:
            new_level = []
            for i in range(0, len(hashes), 2):
                left = hashes[i]
                right = hashes[i + 1] if i + 1 < len(hashes) else Empty
                new_level.append(hash_it(left + right))
            hashes = new_level

        return hashes[0]
    
    def generate_proof(self, index):
        proof = []
        hashes = []
        for i in range(2**Depth):
            hashes.append(self.get(i))
        for i in range(Depth):
            if index % 2 == 0:
                sibling = hashes[index +1] if index + 1 < len(hashes) else Empty
            else:
                sibling = hashes[index - 1]
            proof.append(sibling)

            new_level = []

            for i in range(0, len(hashes), 2):
                left = hashes[i]
                right = hashes[i+1] if i+1 < len(hashes) else Empty
                new_level.append(hash_it(left + right))
            hashes = new_level
            index //= 2 #index goes up
            
        return proof
    
    def verify(self, index, value, proof):
        current = hash_it(value)

        for sibling in proof:
            if index % 2 == 0:
                current = hash_it(current + sibling)
            else:
                current = hash_it(sibling + current)
            index //= 2
        
        return current == self.compute_root()