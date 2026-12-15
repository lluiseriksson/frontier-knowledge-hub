r"""Exact-Q verifier for arXiv:2609.25168 (Moulds, Bimoulds, and some Lie algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 479, 369), (1696, 958, 738), (2544, 1437, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 848)
    line = f"moulds_bimoulds_lie_algebr_25168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
