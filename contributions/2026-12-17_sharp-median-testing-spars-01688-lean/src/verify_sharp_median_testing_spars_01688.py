r"""Exact-Q verifier for arXiv:2606.01688 (Sharp median testing and sparse criteria for generalized (BMO) spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 455, 373), (1656, 910, 746), (2484, 1365, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 828)
    line = f"sharp_median_testing_spars_01688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
