from smt import SMT

# Test 1: Basic insert and root
tree = SMT()
tree.insert(0, "Alice sent 5 BTC")
tree.insert(3, "Bob sent 3 BTC")
root1 = tree.compute_root()
print("Test 1 - Root:", root1[:16], "...")

# Test 2: Root changes when data changes
tree2 = SMT()
tree2.insert(0, "Alice sent 500 BTC")
tree2.insert(3, "Bob sent 3 BTC")
root2 = tree2.compute_root()
print("Test 2 - Root changed:", root1 != root2)

# Test 3: Empty leaf returns default hash
tree3 = SMT()
print("Test 3 - Empty leaf:", tree3.get(5) == tree3.get(10))

# Test 4: Valid proof
tree4 = SMT()
tree4.insert(3, "Bob sent 3 BTC")
proof = tree4.generate_proof(3)
result = tree4.verify(3, "Bob sent 3 BTC", proof)
print("Test 4 - Valid proof:", result)

# Test 5: Invalid proof
result2 = tree4.verify(3, "wrong data", proof)
print("Test 5 - Invalid proof:", result2)

# Test 6: Multiple inserts
tree5 = SMT()
for i in range(10):
    tree5.insert(i, f"transaction {i}")
root = tree5.compute_root()
print("Test 6 - Multiple inserts root:", root[:16], "...")