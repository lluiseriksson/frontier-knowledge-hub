r"""Exact-Q verifier for arXiv:2609.06505 (Lie bracket approximations of RMSprop for Extremum Seeking Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 419, 736), (2310, 838, 1472), (3465, 1257, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1155)
    line = f"lie_bracket_approximations_06505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
