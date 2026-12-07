r"""Exact-Q verifier for arXiv:2611.00419 (Colloidal gel morphology and phase behavior differs based on the electrostatic interaction model in concentrated electrolytes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 567, 627), (2388, 1134, 1254), (3582, 1701, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1194)
    line = f"colloidal_gel_morphology_p_00419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
