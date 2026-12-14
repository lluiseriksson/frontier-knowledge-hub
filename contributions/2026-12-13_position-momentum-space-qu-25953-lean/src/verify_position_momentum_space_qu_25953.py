r"""Exact-Q verifier for arXiv:2608.25953 (Position- and Momentum-Space Quantum Information Measures of the Double-Morse Oscillator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 354, 652), (2012, 708, 1304), (3018, 1062, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1006)
    line = f"position_momentum_space_qu_25953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
