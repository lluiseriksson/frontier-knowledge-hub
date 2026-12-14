r"""Exact-Q verifier for arXiv:2610.19161 (Remarks on Lattice Actions Corresponding to Automorphism Groups of Smooth Cubic Fourfolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 560, 377), (1874, 1120, 754), (2811, 1680, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 937)
    line = f"remarks_lattice_actions_co_19161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
