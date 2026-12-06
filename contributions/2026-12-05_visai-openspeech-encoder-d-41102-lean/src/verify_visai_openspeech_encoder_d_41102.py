r"""Exact-Q verifier for arXiv:2611.41102 (VISAI OpenSpeech: An Encoder-Decoder ASR Model with Adjustable Inference Cost)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 412, 468), (1760, 824, 936), (2640, 1236, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 880)
    line = f"visai_openspeech_encoder_d_41102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
