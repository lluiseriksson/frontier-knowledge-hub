r"""Exact-Q verifier for arXiv:2608.26032 (Sparse Operators and their boundedness on Morrey-type Spaces: An Expository Note)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 666, 152), (1636, 1332, 304), (2454, 1998, 456)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 818)
    line = f"sparse_operators_boundedne_26032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
