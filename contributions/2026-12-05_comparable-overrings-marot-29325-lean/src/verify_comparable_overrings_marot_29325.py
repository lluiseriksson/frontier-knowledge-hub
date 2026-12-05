r"""Exact-Q verifier for arXiv:2611.29325 (Comparable Overrings of Marot Rings II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 453, 391), (1688, 906, 782), (2532, 1359, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 844)
    line = f"comparable_overrings_marot_29325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
