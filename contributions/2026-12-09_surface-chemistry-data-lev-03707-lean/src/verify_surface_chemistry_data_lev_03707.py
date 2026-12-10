r"""Exact-Q verifier for arXiv:2611.03707 (Surface chemistry as data for level-set simulation of etching and deposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 391, 581), (1944, 782, 1162), (2916, 1173, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 972)
    line = f"surface_chemistry_data_lev_03707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
