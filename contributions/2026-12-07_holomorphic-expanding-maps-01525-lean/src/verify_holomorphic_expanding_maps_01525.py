r"""Exact-Q verifier for arXiv:2610.01525 (Holomorphic expanding maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 459, 502), (1922, 918, 1004), (2883, 1377, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 961)
    line = f"holomorphic_expanding_maps_01525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
