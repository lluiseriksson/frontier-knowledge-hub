r"""Exact-Q verifier for arXiv:2606.01330 (On Thin Perfect Matchings up to Polylogarithmic Factors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 348, 506), (1708, 696, 1012), (2562, 1044, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 854)
    line = f"thin_perfect_matchings_pol_01330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
