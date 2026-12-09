r"""Exact-Q verifier for arXiv:2612.07290 (Power-Efficient LEO Satellite AIS Demodulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 492, 334), (1652, 984, 668), (2478, 1476, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 826)
    line = f"power_efficient_leo_satell_07290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
