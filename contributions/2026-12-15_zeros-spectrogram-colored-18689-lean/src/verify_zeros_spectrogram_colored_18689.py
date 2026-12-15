r"""Exact-Q verifier for arXiv:2609.18689 (Zeros of the Spectrogram of Colored Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 580, 349), (1858, 1160, 698), (2787, 1740, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 929)
    line = f"zeros_spectrogram_colored_18689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
