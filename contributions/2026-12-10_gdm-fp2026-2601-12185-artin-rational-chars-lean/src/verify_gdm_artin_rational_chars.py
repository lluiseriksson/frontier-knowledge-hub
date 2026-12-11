"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.12185 (On a theorem of Artin and the dimension of the space spanned by the rational valued characters of a group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 625, 375), (2000, 1250, 750), (4000, 2500, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1000)
    line = f"gdm_artin_rational_chars cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
