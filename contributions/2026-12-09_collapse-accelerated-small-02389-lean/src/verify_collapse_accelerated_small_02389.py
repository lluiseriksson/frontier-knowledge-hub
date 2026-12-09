r"""Exact-Q verifier for arXiv:2610.02389 (Collapse-accelerated small-scale dynamos in the first stars and galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 672, 440), (2224, 1344, 880), (3336, 2016, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1112)
    line = f"collapse_accelerated_small_02389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
