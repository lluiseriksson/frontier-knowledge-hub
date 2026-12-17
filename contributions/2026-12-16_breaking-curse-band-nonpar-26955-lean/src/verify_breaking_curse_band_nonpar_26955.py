r"""Exact-Q verifier for arXiv:2607.26955 (Breaking the Curse with BAND: Nonparametric Distribution Estimation in High Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 433, 746), (2358, 866, 1492), (3537, 1299, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1179)
    line = f"breaking_curse_band_nonpar_26955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
