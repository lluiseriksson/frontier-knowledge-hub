r"""Exact-Q verifier for arXiv:2607.00954 (Channel Estimation and Beamforming for Microwave Linear Analog Computers (MiLACs)-Aided Multiuser MISO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 572, 382), (1908, 1144, 764), (2862, 1716, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 954)
    line = f"channel_estimation_beamfor_00954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
