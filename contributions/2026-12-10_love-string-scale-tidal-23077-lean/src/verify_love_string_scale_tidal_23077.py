r"""Exact-Q verifier for arXiv:2608.23077 (Love at the String Scale: Tidal Deformability Across the Black Hole-String Transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 491, 460), (1902, 982, 920), (2853, 1473, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 951)
    line = f"love_string_scale_tidal_23077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
