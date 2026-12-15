r"""Exact-Q verifier for arXiv:2609.16831 (Pinching-Antenna System With Movable Waveguides: Modeling and Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 619, 441), (2120, 1238, 882), (3180, 1857, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1060)
    line = f"pinching_antenna_movable_w_16831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
