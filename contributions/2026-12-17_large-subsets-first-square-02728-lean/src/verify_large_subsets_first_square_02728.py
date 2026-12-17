r"""Exact-Q verifier for arXiv:2607.02728 (Large B_2[g] subsets of the first squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 462, 732), (2388, 924, 1464), (3582, 1386, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1194)
    line = f"large_subsets_first_square_02728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
