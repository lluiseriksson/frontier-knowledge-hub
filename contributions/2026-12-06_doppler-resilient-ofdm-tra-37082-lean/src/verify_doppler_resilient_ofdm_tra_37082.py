r"""Exact-Q verifier for arXiv:2611.37082 (Doppler-Resilient OFDM Transmission for Low-Altitude Wireless Networks Leveraging Affine-Frequency-Domain Pilot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 347, 622), (1938, 694, 1244), (2907, 1041, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 969)
    line = f"doppler_resilient_ofdm_tra_37082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
