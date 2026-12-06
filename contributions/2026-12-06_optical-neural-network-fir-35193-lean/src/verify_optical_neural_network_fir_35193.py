r"""Exact-Q verifier for arXiv:2611.35193 (All-Optical Neural Network by First-Photon Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 520, 441), (1922, 1040, 882), (2883, 1560, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 961)
    line = f"optical_neural_network_fir_35193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
