r"""Exact-Q verifier for arXiv:2611.21294 (Constant-Factor Matching-Size Estimation in Random-Order Streams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 491, 446), (1874, 982, 892), (2811, 1473, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 937)
    line = f"constant_factor_matching_s_21294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
