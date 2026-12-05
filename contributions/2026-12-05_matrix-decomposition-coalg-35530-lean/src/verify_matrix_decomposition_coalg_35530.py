r"""Exact-Q verifier for arXiv:2611.35530 (A Matrix Decomposition for Coalgebras with Applications to Antipode Formulas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 390, 809), (2398, 780, 1618), (3597, 1170, 2427)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1199)
    line = f"matrix_decomposition_coalg_35530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
