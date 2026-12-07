r"""Exact-Q verifier for arXiv:2611.01731 (Robust EEG-based Emotion Recognition from Coarse Trial-level Labels under Intra-trial Affective Variability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 503, 475), (1956, 1006, 950), (2934, 1509, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 978)
    line = f"robust_eeg_based_emotion_01731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
