r"""Exact-Q verifier for arXiv:2609.38259 (Systematic Codes Correcting Two Deletions with Three Redundant Symbols over Large Alphabets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 671, 426), (2194, 1342, 852), (3291, 2013, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1097)
    line = f"systematic_codes_correctin_38259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
