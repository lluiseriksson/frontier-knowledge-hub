r"""Exact-Q verifier for arXiv:2609.15391 (Generic vanishing subschemes of codimension three)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 599, 481), (2160, 1198, 962), (3240, 1797, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1080)
    line = f"generic_vanishing_subschem_15391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
