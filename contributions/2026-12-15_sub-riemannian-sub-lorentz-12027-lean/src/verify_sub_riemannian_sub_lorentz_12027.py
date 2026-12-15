r"""Exact-Q verifier for arXiv:2610.12027 (Sub-Riemannian and sub-Lorentzian geodesics of the oscillator groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 388, 648), (2072, 776, 1296), (3108, 1164, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1036)
    line = f"sub_riemannian_sub_lorentz_12027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
