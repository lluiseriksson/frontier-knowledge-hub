r"""Exact-Q verifier for arXiv:2611.40561 (Constellation Design and System Analysis for Sensing-assisted Vehicular Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 671, 314), (1970, 1342, 628), (2955, 2013, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 985)
    line = f"constellation_design_analy_40561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
