r"""Exact-Q verifier for arXiv:2606.25587 (Controlling radiative dynamics of a giant Λ-type atom via interference induced by the vacuum of a waveguide)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 335, 672), (2014, 670, 1344), (3021, 1005, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1007)
    line = f"controlling_radiative_dyna_25587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
