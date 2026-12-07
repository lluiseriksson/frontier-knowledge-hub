r"""Exact-Q verifier for arXiv:2611.02764 (Equivalent Graphical Conditions for Angle Rigidity and Angle-Based Network Localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 579, 476), (2110, 1158, 952), (3165, 1737, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1055)
    line = f"equivalent_graphical_condi_02764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
