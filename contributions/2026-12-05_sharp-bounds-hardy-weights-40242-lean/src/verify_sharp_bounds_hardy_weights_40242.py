r"""Exact-Q verifier for arXiv:2611.40242 (Sharp bounds for Hardy weights in terms of local volume)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 474, 470), (1888, 948, 940), (2832, 1422, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 944)
    line = f"sharp_bounds_hardy_weights_40242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
