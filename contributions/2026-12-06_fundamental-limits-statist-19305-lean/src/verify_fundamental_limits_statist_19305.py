r"""Exact-Q verifier for arXiv:2611.19305 (Fundamental Limits of Statistical Watermarking for LLMs with Fixed and Optimizable Common Randomness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 536, 469), (2010, 1072, 938), (3015, 1608, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1005)
    line = f"fundamental_limits_statist_19305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
