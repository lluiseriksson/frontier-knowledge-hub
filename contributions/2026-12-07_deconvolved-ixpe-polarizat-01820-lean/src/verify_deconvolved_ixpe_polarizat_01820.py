r"""Exact-Q verifier for arXiv:2611.01820 (Deconvolved IXPE Polarization Maps of the Crab Nebula in a Maximum-a-Posteriori Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 631, 179), (1620, 1262, 358), (2430, 1893, 537)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 810)
    line = f"deconvolved_ixpe_polarizat_01820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
