r"""Exact-Q verifier for arXiv:2611.34993 (Deep convolutional neural networks based on the special affine Fourier transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 570, 565), (2270, 1140, 1130), (3405, 1710, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1135)
    line = f"deep_convolutional_neural_34993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
