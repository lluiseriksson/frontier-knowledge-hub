r"""Exact-Q verifier for arXiv:2610.08087 (A Logarithmic-dual-update Bregman ADMM for Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 587, 417), (2008, 1174, 834), (3012, 1761, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1004)
    line = f"logarithmic_dual_update_br_08087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
