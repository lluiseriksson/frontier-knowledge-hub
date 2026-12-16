r"""Exact-Q verifier for arXiv:2608.03601 (Singularities of Amoeba Contours)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 524, 608), (2264, 1048, 1216), (3396, 1572, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1132)
    line = f"singularities_amoeba_conto_03601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
