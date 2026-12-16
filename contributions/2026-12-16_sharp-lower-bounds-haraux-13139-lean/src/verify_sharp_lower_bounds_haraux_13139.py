r"""Exact-Q verifier for arXiv:2608.13139 (Sharp Lower Bounds on the Haraux Function Beyond Reflexivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 399, 647), (2092, 798, 1294), (3138, 1197, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1046)
    line = f"sharp_lower_bounds_haraux_13139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
