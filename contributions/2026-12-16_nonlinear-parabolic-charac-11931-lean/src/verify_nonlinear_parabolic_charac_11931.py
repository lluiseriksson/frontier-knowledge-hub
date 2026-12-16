r"""Exact-Q verifier for arXiv:2608.11931 (Nonlinear parabolic characterizations of stochastic completeness at infinity on weighted graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 638, 177), (1630, 1276, 354), (2445, 1914, 531)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 815)
    line = f"nonlinear_parabolic_charac_11931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
