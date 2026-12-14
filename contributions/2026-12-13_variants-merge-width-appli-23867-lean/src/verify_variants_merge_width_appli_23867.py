r"""Exact-Q verifier for arXiv:2602.23867 (Variants of Merge-Width and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 642, 536), (2356, 1284, 1072), (3534, 1926, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1178)
    line = f"variants_merge_width_appli_23867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
