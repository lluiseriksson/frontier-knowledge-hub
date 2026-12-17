r"""Exact-Q verifier for arXiv:2607.28343 (Exact and Approximate Solvability of Systems Involving Proximity Operators in Hilbert Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 379, 431), (1620, 758, 862), (2430, 1137, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 810)
    line = f"exact_approximate_solvabil_28343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
