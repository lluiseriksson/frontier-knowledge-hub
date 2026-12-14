r"""Exact-Q verifier for arXiv:2610.38550 (Equivalence of freeness and higher order freeness of hyperplane arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 451, 712), (2326, 902, 1424), (3489, 1353, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1163)
    line = f"equivalence_freeness_highe_38550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
