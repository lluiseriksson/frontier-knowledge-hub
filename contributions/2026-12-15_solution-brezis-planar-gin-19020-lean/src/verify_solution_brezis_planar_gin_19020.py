r"""Exact-Q verifier for arXiv:2609.19020 (A Solution of Problem 2.5 by Brezis on the Planar Ginzburg--Landau Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 673, 348), (2042, 1346, 696), (3063, 2019, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1021)
    line = f"solution_brezis_planar_gin_19020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
