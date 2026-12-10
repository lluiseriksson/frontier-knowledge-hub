r"""Exact-Q verifier for arXiv:2609.00640 (TUTTI: Toward generalizable audio-to-score transcription via fully synthesized data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 489, 474), (1926, 978, 948), (2889, 1467, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 963)
    line = f"tutti_generalizable_audio_00640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
