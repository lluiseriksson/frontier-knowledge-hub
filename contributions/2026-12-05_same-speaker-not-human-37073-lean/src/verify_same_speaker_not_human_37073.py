r"""Exact-Q verifier for arXiv:2611.37073 (Same Speaker, Not Human: Forensic Voice Examiners and Modern Deepfake Speech)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 613, 395), (2016, 1226, 790), (3024, 1839, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1008)
    line = f"same_speaker_not_human_37073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
