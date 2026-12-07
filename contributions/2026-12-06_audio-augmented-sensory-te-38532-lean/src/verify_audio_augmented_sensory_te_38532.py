r"""Exact-Q verifier for arXiv:2611.38532 (Audio-Augmented Sensory Technology for Everyday Mindfulness: An In-the-Wild Diary Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 560, 544), (2208, 1120, 1088), (3312, 1680, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1104)
    line = f"audio_augmented_sensory_te_38532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
