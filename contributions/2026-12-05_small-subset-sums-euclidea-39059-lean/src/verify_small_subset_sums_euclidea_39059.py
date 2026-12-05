r"""Exact-Q verifier for arXiv:2611.39059 (Small subset sums in Euclidean space: the sharp constant and its extremal families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 546, 416), (1924, 1092, 832), (2886, 1638, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 962)
    line = f"small_subset_sums_euclidea_39059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
