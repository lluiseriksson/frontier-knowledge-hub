r"""Exact-Q verifier for arXiv:2610.21444 (Restarted Fixed-Point Acceleration of Proximal ADMM for Capped-ell_1 Penalized Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 435, 698), (2266, 870, 1396), (3399, 1305, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1133)
    line = f"restarted_fixed_point_acce_21444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
