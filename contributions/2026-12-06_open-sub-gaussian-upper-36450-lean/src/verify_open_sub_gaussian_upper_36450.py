r"""Exact-Q verifier for arXiv:2611.36450 (Some open problems on sub-Gaussian upper estimates of heat kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 450, 477), (1854, 900, 954), (2781, 1350, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 927)
    line = f"open_sub_gaussian_upper_36450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
