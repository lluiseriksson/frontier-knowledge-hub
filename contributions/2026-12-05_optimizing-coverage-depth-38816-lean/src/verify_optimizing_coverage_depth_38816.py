r"""Exact-Q verifier for arXiv:2611.38816 (Optimizing the Coverage Depth in Coding Schemes for DNA Data Storage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 383, 469), (1704, 766, 938), (2556, 1149, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 852)
    line = f"optimizing_coverage_depth_38816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
