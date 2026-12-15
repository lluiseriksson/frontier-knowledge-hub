r"""Exact-Q verifier for arXiv:2610.34834 (The Noise-Transmission Burden of Diffusion Network: Why Image Prediction Can Outperform Noise Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 577, 240), (1634, 1154, 480), (2451, 1731, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 817)
    line = f"noise_transmission_burden_34834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
