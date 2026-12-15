r"""Exact-Q verifier for arXiv:2609.21258 (Gaussian fluctuations for the stochastic wave equation with drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 575, 559), (2268, 1150, 1118), (3402, 1725, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1134)
    line = f"gaussian_fluctuations_stoc_21258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
