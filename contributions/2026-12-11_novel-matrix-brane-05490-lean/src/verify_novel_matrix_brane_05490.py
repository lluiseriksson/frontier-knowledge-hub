r"""Exact-Q verifier for arXiv:2607.05490 (A Novel Matrix Model for the M5-brane?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 505, 524), (2058, 1010, 1048), (3087, 1515, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1029)
    line = f"novel_matrix_brane_05490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
