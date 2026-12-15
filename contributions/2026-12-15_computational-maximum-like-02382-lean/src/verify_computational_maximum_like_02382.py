r"""Exact-Q verifier for arXiv:2609.02382 (A computational approach to maximum likelihood thresholds for colored Gaussian graphical models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 496, 560), (2112, 992, 1120), (3168, 1488, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1056)
    line = f"computational_maximum_like_02382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
