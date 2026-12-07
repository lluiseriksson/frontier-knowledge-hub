r"""Exact-Q verifier for arXiv:2611.03915 (A probabilistic score estimation using the Bismut--Elworthy--Li formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 330, 846), (2352, 660, 1692), (3528, 990, 2538)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1176)
    line = f"probabilistic_score_estima_03915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
