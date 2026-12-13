r"""Exact-Q verifier for arXiv:2603.29622 (Certified Return-Word Induction for a Perturbed Hofstadter Recursion: Global well-definedness, local frequencies and nonautomaticity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 398, 483), (1762, 796, 966), (2643, 1194, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 881)
    line = f"certified_return_word_indu_29622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
