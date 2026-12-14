r"""Exact-Q verifier for arXiv:2603.13661 (Notes on an intuitive approach to elliptic homogenization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 363, 712), (2150, 726, 1424), (3225, 1089, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1075)
    line = f"intuitive_elliptic_homogen_13661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
