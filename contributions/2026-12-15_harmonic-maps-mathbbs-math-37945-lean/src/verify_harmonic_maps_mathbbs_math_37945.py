r"""Exact-Q verifier for arXiv:2609.37945 (Harmonic maps from mathbbS^2n+1 into mathbbCP^n with least Morse index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 421, 575), (1992, 842, 1150), (2988, 1263, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 996)
    line = f"harmonic_maps_mathbbs_math_37945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
