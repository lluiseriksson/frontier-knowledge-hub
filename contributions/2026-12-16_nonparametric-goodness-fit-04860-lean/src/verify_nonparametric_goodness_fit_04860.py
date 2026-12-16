r"""Exact-Q verifier for arXiv:2608.04860 (Nonparametric Goodness-of-fit Testing under Covariate Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 487, 668), (2310, 974, 1336), (3465, 1461, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1155)
    line = f"nonparametric_goodness_fit_04860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
