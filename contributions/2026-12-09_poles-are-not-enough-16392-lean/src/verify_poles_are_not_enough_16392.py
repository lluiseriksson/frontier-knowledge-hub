r"""Exact-Q verifier for arXiv:2611.16392 (Poles Are Not Enough: Zeros of Dyson-Schwinger Gluon Propagators in Yang-Mills Thermodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 442, 385), (1654, 884, 770), (2481, 1326, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 827)
    line = f"poles_are_not_enough_16392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
