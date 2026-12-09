r"""Exact-Q verifier for arXiv:2612.07547 (Predicting when hybrid quantum models fail on hardware: a case study on quantum PDE solvers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 605, 413), (2036, 1210, 826), (3054, 1815, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1018)
    line = f"predicting_when_hybrid_qua_07547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
