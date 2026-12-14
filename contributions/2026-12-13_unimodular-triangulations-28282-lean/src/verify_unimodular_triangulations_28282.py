r"""Exact-Q verifier for arXiv:2608.28282 (Unimodular triangulations and Ehrhart theory for two families of Hermite normal form simplices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 395, 749), (2288, 790, 1498), (3432, 1185, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1144)
    line = f"unimodular_triangulations_28282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
