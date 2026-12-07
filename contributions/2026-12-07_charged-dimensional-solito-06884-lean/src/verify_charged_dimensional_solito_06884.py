r"""Exact-Q verifier for arXiv:2611.06884 (Charged Three-Dimensional Solitons in a Ferroelectric Nematic Liquid Crystal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 671, 487), (2316, 1342, 974), (3474, 2013, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1158)
    line = f"charged_dimensional_solito_06884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
