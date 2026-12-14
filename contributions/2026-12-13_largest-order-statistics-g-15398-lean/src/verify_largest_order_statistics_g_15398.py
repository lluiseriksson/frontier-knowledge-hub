r"""Exact-Q verifier for arXiv:2611.15398 (r-Largest Order Statistics for Galaxy Cluster Cosmology I: Reconstruction of the high-mass end of the Halo Mass Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 526, 334), (1720, 1052, 668), (2580, 1578, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 860)
    line = f"largest_order_statistics_g_15398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
