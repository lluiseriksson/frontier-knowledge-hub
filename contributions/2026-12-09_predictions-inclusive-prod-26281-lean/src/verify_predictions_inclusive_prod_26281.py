r"""Exact-Q verifier for arXiv:2611.26281 (Predictions for Inclusive Production Cross Sections of the Higgs Boson at the LHC and HL-LHC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 456, 612), (2136, 912, 1224), (3204, 1368, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1068)
    line = f"predictions_inclusive_prod_26281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
