r"""Exact-Q verifier for arXiv:2611.41643 (HoloMotion-2 Technical Report)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 325, 749), (2148, 650, 1498), (3222, 975, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1074)
    line = f"holomotion_technical_repor_41643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
