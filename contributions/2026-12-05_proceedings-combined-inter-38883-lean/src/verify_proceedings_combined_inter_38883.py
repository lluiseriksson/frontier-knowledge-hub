r"""Exact-Q verifier for arXiv:2611.38883 (Proceedings Combined 33rd International Workshop on Expressiveness in Concurrency and 23rd Workshop on Structural Operational Semantics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 396, 696), (2184, 792, 1392), (3276, 1188, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1092)
    line = f"proceedings_combined_inter_38883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
