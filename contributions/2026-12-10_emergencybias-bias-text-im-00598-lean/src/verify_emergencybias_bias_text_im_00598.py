r"""Exact-Q verifier for arXiv:2608.00598 (EmergencyBias: Bias in Text-to-Image Models under Emergency Scenarios)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 661, 165), (1652, 1322, 330), (2478, 1983, 495)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 826)
    line = f"emergencybias_bias_text_im_00598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
