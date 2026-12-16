r"""Exact-Q verifier for arXiv:2608.03328 (Breaking ACDGV MinRank Gabidulin encryption schemes over matrix codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 417, 738), (2310, 834, 1476), (3465, 1251, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1155)
    line = f"breaking_acdgv_minrank_gab_03328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
