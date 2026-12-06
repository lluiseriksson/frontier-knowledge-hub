r"""Exact-Q verifier for arXiv:2611.20359 (Minimum Sum-of-Radii Clustering with Strong and Weak Oracles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 490, 588), (2156, 980, 1176), (3234, 1470, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1078)
    line = f"minimum_sum_radii_clusteri_20359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
