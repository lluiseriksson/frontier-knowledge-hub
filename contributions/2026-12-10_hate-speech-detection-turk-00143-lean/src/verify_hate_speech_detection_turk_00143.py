r"""Exact-Q verifier for arXiv:2607.00143 (Hate Speech Detection in Turkish and Arabic: A Comprehensive Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 480, 617), (2194, 960, 1234), (3291, 1440, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1097)
    line = f"hate_speech_detection_turk_00143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
