# Sparse Merkle Tree

A Sparse Merkle Tree implementation in Python using SHA-3 (sha3_256) as the hashing algorithm.

## What is a Sparse Merkle Tree?

A Merkle Tree where the total number of leaves is fixed (2^depth) but most are empty.
Empty leaves use a default hash value — sha3_256 of an empty string.
Only non-empty leaves are stored, making it memory efficient.

## Features

- Insert key-value pairs
- Retrieve values by index
- Compute root hash
- Generate proof of inclusion
- Verify proof of inclusion

## How it works

1. Each leaf is hashed with SHA-3
2. Empty leaves use a default hash: sha3_256(b"")
3. Leaves are combined pairwise bottom-up to compute the root
4. A single bit change in any leaf changes the root completely (avalanche effect)

## Usage
```python
from smt import SMT

tree = SMT()
tree.insert(0, "Alice sent 5 BTC")
tree.insert(3, "Bob sent 3 BTC")

root = tree.compute_root()

proof = tree.generate_proof(3)
valid = tree.verify(3, "Bob sent 3 BTC", proof)
print(valid)  # True
```

## Parameters

- `Depth = 8` — tree depth, supports 2^8 = 256 leaves
- `Empty` — default hash for empty leaves: sha3_256(b"")

## Requirements

Python 3.x — no external dependencies, stdlib only.