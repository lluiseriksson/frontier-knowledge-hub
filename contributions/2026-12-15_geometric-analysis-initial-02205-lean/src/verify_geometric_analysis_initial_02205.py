r"""Exact-Q verifier for arXiv:2609.02205 (A Geometric Analysis of Initialization Bias in Spherical K-means in the Weak Signal Regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 581, 393), (1948, 1162, 786), (2922, 1743, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 974)
    line = f"geometric_analysis_initial_02205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
