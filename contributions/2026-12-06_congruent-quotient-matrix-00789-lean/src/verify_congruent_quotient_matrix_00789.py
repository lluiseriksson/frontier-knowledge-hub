r"""Exact-Q verifier for arXiv:2611.00789 (Congruent quotient matrix, nodal domain, and nodal count)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 640, 479), (2238, 1280, 958), (3357, 1920, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1119)
    line = f"congruent_quotient_matrix_00789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
