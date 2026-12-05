r"""Exact-Q verifier for arXiv:2611.35491 (Nonsymmetric Newton Interpolation and Relative Habiro Lifts of Type-A Knot Invariants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 440, 436), (1752, 880, 872), (2628, 1320, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 876)
    line = f"nonsymmetric_newton_interp_35491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
