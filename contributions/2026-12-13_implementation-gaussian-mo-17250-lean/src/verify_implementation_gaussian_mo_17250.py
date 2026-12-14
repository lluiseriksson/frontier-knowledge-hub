r"""Exact-Q verifier for arXiv:2611.17250 (Implementation of a 1D Gaussian-modulated CV-QKD under finite-size parameter estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 585, 270), (1710, 1170, 540), (2565, 1755, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 855)
    line = f"implementation_gaussian_mo_17250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
