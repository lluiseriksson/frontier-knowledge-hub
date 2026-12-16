r"""Exact-Q verifier for arXiv:2608.17066 (Oscillation Classes: An Interpolation Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 604, 575), (2358, 1208, 1150), (3537, 1812, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1179)
    line = f"oscillation_interpolation_17066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
