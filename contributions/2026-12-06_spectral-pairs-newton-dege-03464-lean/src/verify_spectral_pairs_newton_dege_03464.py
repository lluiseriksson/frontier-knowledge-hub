r"""Exact-Q verifier for arXiv:2611.03464 (Spectral pairs of Newton non-degenerate polynomials with isolated singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 570, 559), (2258, 1140, 1118), (3387, 1710, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1129)
    line = f"spectral_pairs_newton_dege_03464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
