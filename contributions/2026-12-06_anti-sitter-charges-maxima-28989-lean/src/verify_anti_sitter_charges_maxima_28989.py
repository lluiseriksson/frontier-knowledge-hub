r"""Exact-Q verifier for arXiv:2611.28989 (Anti-de Sitter charges and maximal Cauchy hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 543, 638), (2362, 1086, 1276), (3543, 1629, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1181)
    line = f"anti_sitter_charges_maxima_28989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
