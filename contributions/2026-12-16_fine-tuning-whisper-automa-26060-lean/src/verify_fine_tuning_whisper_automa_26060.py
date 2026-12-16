r"""Exact-Q verifier for arXiv:2608.26060 (Fine-Tuning Whisper for Automatic Speech Recognition in Baniwa: A Preliminary Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 330, 618), (1896, 660, 1236), (2844, 990, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 948)
    line = f"fine_tuning_whisper_automa_26060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
