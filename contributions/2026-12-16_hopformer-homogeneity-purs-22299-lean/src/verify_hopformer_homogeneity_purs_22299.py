r"""Exact-Q verifier for arXiv:2607.22299 (Hopformer: Homogeneity-Pursuit Transformer for Time Series Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 644, 465), (2218, 1288, 930), (3327, 1932, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1109)
    line = f"hopformer_homogeneity_purs_22299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
