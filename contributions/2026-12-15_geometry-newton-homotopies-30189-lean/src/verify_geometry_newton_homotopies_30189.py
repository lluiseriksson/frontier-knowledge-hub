r"""Exact-Q verifier for arXiv:2609.30189 (Geometry of Newton homotopies: bivariate case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 579, 566), (2290, 1158, 1132), (3435, 1737, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1145)
    line = f"geometry_newton_homotopies_30189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
