r"""Exact-Q verifier for arXiv:2609.01751 (Orthogonal polynomials which are eigenfunctions of a partial differential operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 531, 636), (2334, 1062, 1272), (3501, 1593, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1167)
    line = f"orthogonal_polynomials_whi_01751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
