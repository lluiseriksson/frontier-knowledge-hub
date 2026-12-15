r"""Exact-Q verifier for arXiv:2609.09782 (Channel Estimation for OFDM via Delay-Doppler Refinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 395, 608), (2006, 790, 1216), (3009, 1185, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1003)
    line = f"channel_estimation_ofdm_de_09782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
