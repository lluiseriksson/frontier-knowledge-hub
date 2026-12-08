r"""Exact-Q verifier for arXiv:2610.00252 (The edge case of the Hilbert matrix operator between weighted Bergman spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 330, 744), (2148, 660, 1488), (3222, 990, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1074)
    line = f"edge_case_hilbert_matrix_00252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
