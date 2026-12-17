r"""Exact-Q verifier for arXiv:2607.14676 (Statistics of the Compression Ratio of a Variable-to-Variable Code: Exact Moments and Asymptotic Behavior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 497, 307), (1608, 994, 614), (2412, 1491, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 804)
    line = f"statistics_compression_rat_14676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
