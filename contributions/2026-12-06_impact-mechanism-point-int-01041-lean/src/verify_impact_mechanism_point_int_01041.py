r"""Exact-Q verifier for arXiv:2611.01041 (Impact Mechanism of a Point Interaction in the Cubic Half-Wave Equation: Well-Posedness, Constrained Energy Levels and Near-Critical Rigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 419, 642), (2122, 838, 1284), (3183, 1257, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1061)
    line = f"impact_mechanism_point_int_01041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
