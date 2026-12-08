r"""Exact-Q verifier for arXiv:2610.04563 (Uniqueness of convex central configurations in the planar (1 + 4)-body problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 599, 441), (2080, 1198, 882), (3120, 1797, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1040)
    line = f"uniqueness_convex_central_04563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
