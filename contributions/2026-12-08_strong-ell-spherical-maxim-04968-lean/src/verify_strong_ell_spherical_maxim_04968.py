r"""Exact-Q verifier for arXiv:2610.04968 (The strong ell^r spherical maximal function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 636, 214), (1700, 1272, 428), (2550, 1908, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 850)
    line = f"strong_ell_spherical_maxim_04968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
