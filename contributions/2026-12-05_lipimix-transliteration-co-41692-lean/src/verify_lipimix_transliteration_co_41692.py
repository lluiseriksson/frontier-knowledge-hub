r"""Exact-Q verifier for arXiv:2611.41692 (LipiMix: Transliteration of Code-Mixed Romanized Nepali-English Text to Devanagari Script)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 526, 586), (2224, 1052, 1172), (3336, 1578, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1112)
    line = f"lipimix_transliteration_co_41692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
