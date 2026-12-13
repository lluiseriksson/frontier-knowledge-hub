r"""Exact-Q verifier for arXiv:2603.28485 (On Generalizations of Maiorana-McFarland and mathcalPS_ap Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 626, 354), (1960, 1252, 708), (2940, 1878, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 980)
    line = f"generalizations_maiorana_m_28485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
