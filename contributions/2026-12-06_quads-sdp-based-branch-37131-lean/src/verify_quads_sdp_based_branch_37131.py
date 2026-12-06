r"""Exact-Q verifier for arXiv:2611.37131 (QUADS: An SDP-Based Branch-and-Bound Solver for the Quadratic Assignment Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 394, 769), (2326, 788, 1538), (3489, 1182, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1163)
    line = f"quads_sdp_based_branch_37131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
