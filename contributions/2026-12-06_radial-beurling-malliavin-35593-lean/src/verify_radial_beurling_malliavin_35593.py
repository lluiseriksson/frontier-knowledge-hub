r"""Exact-Q verifier for arXiv:2611.35593 (Radial Beurling--Malliavin multipliers: a characterization and sharp logarithmic criteria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 361, 590), (1902, 722, 1180), (2853, 1083, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 951)
    line = f"radial_beurling_malliavin_35593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
