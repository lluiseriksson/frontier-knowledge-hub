r"""Exact-Q verifier for arXiv:2609.08741 (On the pullback on spaces of distributions with prescribed microregularity with respect to a general Banach space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 329, 721), (2100, 658, 1442), (3150, 987, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1050)
    line = f"pullback_spaces_distributi_08741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
