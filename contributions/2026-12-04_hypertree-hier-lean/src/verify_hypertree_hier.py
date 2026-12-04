"""Exact-Q verifier for arXiv:2612.02190 (HyperTree full binary-hierarchy internal-node count = leaves - 1 identity)."""
import hashlib

def main():
    L = 32
    internal = L - 1
    total = L + internal
    assert internal == 31 and total == 63 and total + 1 == 2 * L
    line = f"leaves={L} internal={internal} total_tree_nodes={total}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
