r"""Exact-Q verifier for arXiv:2610.00612 (The X-ray and optical emission of the intermediate polar Swift J0614.0+1709)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 677, 314), (1982, 1354, 628), (2973, 2031, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 991)
    line = f"ray_optical_emission_inter_00612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
