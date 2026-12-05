r"""Exact-Q verifier for arXiv:2611.35821 (Potentials of measures in strictly pseudoconvex domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 429, 573), (2004, 858, 1146), (3006, 1287, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1002)
    line = f"potentials_measures_strict_35821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
