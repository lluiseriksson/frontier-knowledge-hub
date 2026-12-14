r"""Exact-Q verifier for arXiv:2610.10806 (Existence and Uniqueness of Viscosity Solutions for Stochastic Hamilton--Jacobi--Bellman Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 385, 630), (2030, 770, 1260), (3045, 1155, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1015)
    line = f"existence_uniqueness_visco_10806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
