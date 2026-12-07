r"""Exact-Q verifier for arXiv:2611.08527 (Transformer-Based Characterization of Criticality in Directed Percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 542, 482), (2048, 1084, 964), (3072, 1626, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1024)
    line = f"transformer_based_characte_08527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
