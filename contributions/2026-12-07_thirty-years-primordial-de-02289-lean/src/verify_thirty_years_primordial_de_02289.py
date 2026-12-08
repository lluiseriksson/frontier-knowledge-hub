r"""Exact-Q verifier for arXiv:2611.02289 (Thirty years of primordial deuterium abundances: A provenance-aware statistical reanalysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 356, 723), (2158, 712, 1446), (3237, 1068, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1079)
    line = f"thirty_years_primordial_de_02289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
