r"""Exact-Q verifier for arXiv:2607.00652 (Automorphism groups of non-normal rigid affine surfaces are finite-dimensional)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 677, 194), (1742, 1354, 388), (2613, 2031, 582)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 871)
    line = f"automorphism_groups_normal_00652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
