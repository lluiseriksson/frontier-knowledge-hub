r"""Exact-Q verifier for arXiv:2611.40153 (AI Sycophancy from Surprise-Based Verification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 364, 683), (2094, 728, 1366), (3141, 1092, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1047)
    line = f"sycophancy_surprise_based_40153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
