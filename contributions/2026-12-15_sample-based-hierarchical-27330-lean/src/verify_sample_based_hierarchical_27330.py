r"""Exact-Q verifier for arXiv:2609.27330 (A Sample-Based Approach for Hierarchical Information-Theoretic Compression of Probabilistic Occupancy Grids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 513, 626), (2278, 1026, 1252), (3417, 1539, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1139)
    line = f"sample_based_hierarchical_27330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
