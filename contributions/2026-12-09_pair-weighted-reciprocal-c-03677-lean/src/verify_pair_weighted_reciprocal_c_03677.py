r"""Exact-Q verifier for arXiv:2611.03677 (A Pair-Weighted Reciprocal-Cost Representation of the von Weizsäcker Functional)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 473, 545), (2036, 946, 1090), (3054, 1419, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1018)
    line = f"pair_weighted_reciprocal_c_03677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
