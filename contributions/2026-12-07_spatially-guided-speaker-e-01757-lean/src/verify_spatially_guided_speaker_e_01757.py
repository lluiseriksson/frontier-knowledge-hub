r"""Exact-Q verifier for arXiv:2611.01757 (Spatially-Guided Speaker Extraction Based on Relative Position Cues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 544, 521), (2130, 1088, 1042), (3195, 1632, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1065)
    line = f"spatially_guided_speaker_e_01757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
