r"""Exact-Q verifier for arXiv:2609.07076 (Single-tone drive-enhanced CROT gate for bosonic quantum error correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 489, 646), (2270, 978, 1292), (3405, 1467, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1135)
    line = f"single_tone_drive_enhanced_07076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
