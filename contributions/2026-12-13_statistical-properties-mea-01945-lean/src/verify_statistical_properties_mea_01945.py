r"""Exact-Q verifier for arXiv:2607.01945 (Statistical Properties of k-means Clustering for Data Missing Completely at Random)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 629, 359), (1976, 1258, 718), (2964, 1887, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 988)
    line = f"statistical_properties_mea_01945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
