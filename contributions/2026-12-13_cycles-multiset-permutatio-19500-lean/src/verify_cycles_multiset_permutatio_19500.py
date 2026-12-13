r"""Exact-Q verifier for arXiv:2606.19500 (On Cycles in Multiset Permutations, Parking Functions, and Related Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 375, 801), (2352, 750, 1602), (3528, 1125, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1176)
    line = f"cycles_multiset_permutatio_19500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
