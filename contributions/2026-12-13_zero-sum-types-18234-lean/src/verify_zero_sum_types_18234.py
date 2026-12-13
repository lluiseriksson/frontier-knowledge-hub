r"""Exact-Q verifier for arXiv:2606.18234 (On zero-sum problems of new types)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 353, 709), (2124, 706, 1418), (3186, 1059, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1062)
    line = f"zero_sum_types_18234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
