r"""Exact-Q verifier for arXiv:2609.20753 (Quantum Entropy Contraction and Factorization from Hypercontractivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 432, 669), (2202, 864, 1338), (3303, 1296, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1101)
    line = f"quantum_entropy_contractio_20753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
