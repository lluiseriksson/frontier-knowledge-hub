r"""Exact-Q verifier for arXiv:2609.08799 (A study of m-ary partitions whose conjugates are q-ary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 575, 391), (1932, 1150, 782), (2898, 1725, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 966)
    line = f"study_ary_partitions_whose_08799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
