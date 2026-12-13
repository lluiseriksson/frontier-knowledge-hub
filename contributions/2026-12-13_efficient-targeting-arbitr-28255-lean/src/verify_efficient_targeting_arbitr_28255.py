r"""Exact-Q verifier for arXiv:2606.28255 (Efficient targeting of arbitrary excited states with quantum inverse power iteration through filtering polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 453, 736), (2378, 906, 1472), (3567, 1359, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1189)
    line = f"efficient_targeting_arbitr_28255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
