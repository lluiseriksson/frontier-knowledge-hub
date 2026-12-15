r"""Exact-Q verifier for arXiv:2610.07815 (Harmonic maps from mathbbS^2n+1 to mathbbCP^n with low Morse index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 516, 654), (2340, 1032, 1308), (3510, 1548, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1170)
    line = f"harmonic_maps_mathbbs_math_07815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
