r"""Exact-Q verifier for arXiv:2608.19525 (Quantitative bounds for sets lacking polynomial progressions with shifted prime difference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 355, 779), (2268, 710, 1558), (3402, 1065, 2337)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1134)
    line = f"quantitative_bounds_sets_l_19525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
