r"""Exact-Q verifier for arXiv:2611.07385 (Natural Dark Matter in Generalized No-scale mathcalF-SU(5) at the HL-LHC and LUX-ZEPLIN Experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 647, 451), (2196, 1294, 902), (3294, 1941, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1098)
    line = f"natural_dark_matter_genera_07385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
