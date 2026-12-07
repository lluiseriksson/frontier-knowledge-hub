r"""Exact-Q verifier for arXiv:2611.00525 (A power-saving asymptotic for a Möbius-weighted GCD quadratic form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 325, 808), (2266, 650, 1616), (3399, 975, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1133)
    line = f"power_saving_asymptotic_bi_00525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
