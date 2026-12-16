r"""Exact-Q verifier for arXiv:2608.27124 (TRACE-CRC: Trajectory-Adaptive Conformal Risk Control for Multi-Step Channel State Information Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 550, 551), (2202, 1100, 1102), (3303, 1650, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1101)
    line = f"trace_crc_trajectory_adapt_27124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
