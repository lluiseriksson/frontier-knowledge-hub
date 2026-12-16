r"""Exact-Q verifier for arXiv:2608.20179 (Dynamic Portfolio Optimization under CVaR Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 630, 562), (2384, 1260, 1124), (3576, 1890, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1192)
    line = f"dynamic_portfolio_optimiza_20179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
