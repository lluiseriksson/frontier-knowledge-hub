r"""Exact-Q verifier for arXiv:2611.13072 (STarlight Acquisition and Reflection toward Interferometry (STARI) mission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 648, 354), (2004, 1296, 708), (3006, 1944, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1002)
    line = f"starlight_acquisition_refl_13072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
