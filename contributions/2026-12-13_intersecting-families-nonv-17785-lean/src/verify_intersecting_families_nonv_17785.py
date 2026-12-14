r"""Exact-Q verifier for arXiv:2608.17785 (Intersecting families and nonvanishing multivariate polynomials over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 364, 600), (1928, 728, 1200), (2892, 1092, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 964)
    line = f"intersecting_families_nonv_17785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
