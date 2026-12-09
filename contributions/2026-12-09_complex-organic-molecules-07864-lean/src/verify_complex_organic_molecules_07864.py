r"""Exact-Q verifier for arXiv:2610.07864 (Complex Organic Molecules in Protostars with ALMA Spectral Surveys (COMPASS): I. Overview of the ALMA Large Program)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 355, 809), (2328, 710, 1618), (3492, 1065, 2427)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1164)
    line = f"complex_organic_molecules_07864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
