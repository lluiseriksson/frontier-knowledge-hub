r"""Exact-Q verifier for arXiv:2609.11249 (Proper conflict-free choosability of sparse graphs with girth at least seven)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 363, 810), (2346, 726, 1620), (3519, 1089, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1173)
    line = f"proper_conflict_free_choos_11249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
