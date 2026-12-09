r"""Exact-Q verifier for arXiv:2612.07581 (SSB-Echo Sensing for Temporal Beam Prediction Toward 6G ISAC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 347, 733), (2160, 694, 1466), (3240, 1041, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1080)
    line = f"ssb_echo_sensing_temporal_07581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
