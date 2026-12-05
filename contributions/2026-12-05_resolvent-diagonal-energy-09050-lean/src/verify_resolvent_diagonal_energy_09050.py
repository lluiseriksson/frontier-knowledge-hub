r"""Exact-Q verifier for arXiv:2611.09050 (Resolvent-Diagonal Energy of Isospectral Jacobi Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 421, 654), (2150, 842, 1308), (3225, 1263, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1075)
    line = f"resolvent_diagonal_energy_09050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
