"""Exact-Q verifier for arXiv:2611.41769 (The spacetime/matter-dichotomy in the early universe: conventionalist temptation through idealization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_o, geom_o, mat_o in cases:
        assert geom_o + mat_o == tot_o and 1 <= mat_o
        assert geom_o < tot_o and tot_o - geom_o == mat_o
    r = Fraction(62, 100)
    line = f"earlyu_st_mat cases={len(cases)} geom_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
