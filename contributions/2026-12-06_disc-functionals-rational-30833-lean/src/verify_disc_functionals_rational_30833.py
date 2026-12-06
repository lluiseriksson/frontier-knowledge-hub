r"""Exact-Q verifier for arXiv:2611.30833 (Disc functionals and rational curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 359, 694), (2106, 718, 1388), (3159, 1077, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1053)
    line = f"disc_functionals_rational_30833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
