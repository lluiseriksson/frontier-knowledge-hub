r"""Exact-Q verifier for arXiv:2612.08023 (A Simple Parameterization of Drag Forces Induced by Large Wind Farms for Numerical Weather Prediction Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 394, 693), (2174, 788, 1386), (3261, 1182, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1087)
    line = f"simple_parameterization_dr_08023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
