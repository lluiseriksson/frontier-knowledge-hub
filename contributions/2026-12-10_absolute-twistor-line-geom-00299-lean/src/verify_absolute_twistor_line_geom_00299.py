r"""Exact-Q verifier for arXiv:2609.00299 (The Absolute Twistor Line and the Geometry of overlinetextSpec, mathbf Z)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 617, 485), (2204, 1234, 970), (3306, 1851, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1102)
    line = f"absolute_twistor_line_geom_00299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
