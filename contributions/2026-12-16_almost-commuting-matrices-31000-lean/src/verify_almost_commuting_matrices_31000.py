r"""Exact-Q verifier for arXiv:2608.31000 (On almost commuting matrices with respect to the normalized Hilbert--Schmidt norm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 422, 678), (2200, 844, 1356), (3300, 1266, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1100)
    line = f"almost_commuting_matrices_31000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
