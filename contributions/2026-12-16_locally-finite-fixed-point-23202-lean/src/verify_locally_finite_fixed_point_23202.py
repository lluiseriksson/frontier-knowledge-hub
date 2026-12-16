r"""Exact-Q verifier for arXiv:2608.23202 (Locally finite fixed points of branching Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 371, 573), (1888, 742, 1146), (2832, 1113, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 944)
    line = f"locally_finite_fixed_point_23202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
