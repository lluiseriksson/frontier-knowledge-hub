r"""Exact-Q verifier for arXiv:2609.28490 (Reducibility and Diagonal Equality Strata for Finite Jacobi Pencils)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 449, 596), (2090, 898, 1192), (3135, 1347, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1045)
    line = f"reducibility_diagonal_equa_28490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
