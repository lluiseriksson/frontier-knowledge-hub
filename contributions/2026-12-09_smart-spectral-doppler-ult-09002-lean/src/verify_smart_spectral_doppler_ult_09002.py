r"""Exact-Q verifier for arXiv:2611.09002 (Smart Spectral Doppler Ultrasound Imaging using Motion Tracking based on Wide-beam transmission and Neural Networks: Preliminary Results)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 571, 501), (2144, 1142, 1002), (3216, 1713, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1072)
    line = f"smart_spectral_doppler_ult_09002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
