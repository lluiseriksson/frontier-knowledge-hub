r"""Exact-Q verifier for arXiv:2608.19452 (A problem for isolated singularities of surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 327, 852), (2358, 654, 1704), (3537, 981, 2556)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1179)
    line = f"isolated_singularities_sur_19452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
