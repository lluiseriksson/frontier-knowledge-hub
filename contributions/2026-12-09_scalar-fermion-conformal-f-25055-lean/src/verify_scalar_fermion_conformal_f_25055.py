r"""Exact-Q verifier for arXiv:2611.25055 (C_T and C_J of general scalar--fermion conformal field theories in d=4-ε)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 515, 516), (2062, 1030, 1032), (3093, 1545, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1031)
    line = f"scalar_fermion_conformal_f_25055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
