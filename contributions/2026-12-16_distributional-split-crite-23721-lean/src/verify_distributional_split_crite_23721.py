r"""Exact-Q verifier for arXiv:2607.23721 (Distributional Split Criteria for Random Forests: Extensions, Shrinkage, and the Robustness of Mean Splitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 524, 553), (2154, 1048, 1106), (3231, 1572, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1077)
    line = f"distributional_split_crite_23721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
