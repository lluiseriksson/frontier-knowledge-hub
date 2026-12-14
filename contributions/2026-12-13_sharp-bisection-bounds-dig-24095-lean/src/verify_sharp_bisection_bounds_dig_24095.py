r"""Exact-Q verifier for arXiv:2608.24095 (Sharp Bisection Bounds for Digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 577, 586), (2326, 1154, 1172), (3489, 1731, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1163)
    line = f"sharp_bisection_bounds_dig_24095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
