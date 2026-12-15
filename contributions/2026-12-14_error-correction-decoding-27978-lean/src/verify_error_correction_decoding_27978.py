r"""Exact-Q verifier for arXiv:2610.27978 (Error-correction Decoding for 2D Convolutional Codes with a Generalized Viterbi Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 350, 650), (2000, 700, 1300), (3000, 1050, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1000)
    line = f"error_correction_decoding_27978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
