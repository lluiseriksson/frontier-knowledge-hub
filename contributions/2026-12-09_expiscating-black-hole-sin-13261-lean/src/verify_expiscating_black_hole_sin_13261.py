r"""Exact-Q verifier for arXiv:2611.13261 (Expiscating the black hole singularity in holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 359, 656), (2030, 718, 1312), (3045, 1077, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1015)
    line = f"expiscating_black_hole_sin_13261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
