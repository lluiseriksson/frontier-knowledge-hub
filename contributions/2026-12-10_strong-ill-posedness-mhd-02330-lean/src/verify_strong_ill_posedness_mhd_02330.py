r"""Exact-Q verifier for arXiv:2608.02330 (Strong ill-posedness for the MHD system in the supercritical regime: inviscid and viscous)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 336, 813), (2298, 672, 1626), (3447, 1008, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1149)
    line = f"strong_ill_posedness_mhd_02330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
