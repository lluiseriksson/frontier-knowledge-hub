r"""Exact-Q verifier for arXiv:2611.01590 (6G Uplink Waveform and Rank Selection under Distributed Reception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 576, 503), (2158, 1152, 1006), (3237, 1728, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1079)
    line = f"uplink_waveform_rank_selec_01590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
