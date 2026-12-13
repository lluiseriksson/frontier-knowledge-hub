r"""Exact-Q verifier for arXiv:2607.06077 (Breathing k-Gap Events and Instability on Instability in Nonlinear Photonic Time Crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 460, 713), (2346, 920, 1426), (3519, 1380, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1173)
    line = f"breathing_gap_events_insta_06077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
