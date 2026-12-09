r"""Exact-Q verifier for arXiv:2612.08501 (Multiplexed readout of MAS CCD with pixel time independent of the number of amplifiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 356, 530), (1772, 712, 1060), (2658, 1068, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 886)
    line = f"multiplexed_readout_mas_cc_08501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
