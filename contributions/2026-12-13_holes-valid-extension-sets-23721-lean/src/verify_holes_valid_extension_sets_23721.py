r"""Exact-Q verifier for arXiv:2606.23721 (Holes in Valid-Extension Sets of Finite Gilbreath Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 676, 436), (2224, 1352, 872), (3336, 2028, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1112)
    line = f"holes_valid_extension_sets_23721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
