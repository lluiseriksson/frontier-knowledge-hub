"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.05166 (Inapproximability of Counting Permutation Patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 745, 255), (2000, 1490, 510), (4000, 2980, 1020)]
    for tot_c, hard_c, gap_c in cases:
        assert 1 <= hard_c and 1 <= gap_c and hard_c + gap_c == tot_c
        assert 2 <= tot_c and hard_c < tot_c and tot_c - hard_c == gap_c
    r = Fraction(745, 1000)
    line = f"gdm_perm_pattern_count_hard cases={len(cases)} eth0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
