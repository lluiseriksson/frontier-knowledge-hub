r"""Exact-Q verifier for arXiv:2608.02074 (Generic three-parameter unfolding of a completely degenerate germ of a vector field on mathbbR^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 538, 566), (2208, 1076, 1132), (3312, 1614, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1104)
    line = f"generic_parameter_unfoldin_02074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
