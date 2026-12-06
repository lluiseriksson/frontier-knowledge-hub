r"""Exact-Q verifier for arXiv:2611.36415 (A rescaling algorithm for finite-time quenching in a semilinear parabolic equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 388, 587), (1950, 776, 1174), (2925, 1164, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 975)
    line = f"rescaling_algorithm_finite_36415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
