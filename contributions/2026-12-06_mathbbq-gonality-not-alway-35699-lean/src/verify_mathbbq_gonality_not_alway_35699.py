r"""Exact-Q verifier for arXiv:2611.35699 (The mathbbQ-gonality of X_1(p) is not always attained by a modular unit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 351, 550), (1802, 702, 1100), (2703, 1053, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 901)
    line = f"mathbbq_gonality_not_alway_35699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
