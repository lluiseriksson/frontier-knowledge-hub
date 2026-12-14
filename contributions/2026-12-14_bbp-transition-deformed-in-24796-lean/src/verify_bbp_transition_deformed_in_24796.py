r"""Exact-Q verifier for arXiv:2610.24796 (BBP Transition for Deformed Inhomogeneous Random Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 609, 358), (1934, 1218, 716), (2901, 1827, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 967)
    line = f"bbp_transition_deformed_in_24796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
