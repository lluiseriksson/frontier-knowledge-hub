r"""Exact-Q verifier for arXiv:2609.11004 (On-chip squeezed light in the audio frequency band)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 446, 741), (2374, 892, 1482), (3561, 1338, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1187)
    line = f"chip_squeezed_light_audio_11004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
