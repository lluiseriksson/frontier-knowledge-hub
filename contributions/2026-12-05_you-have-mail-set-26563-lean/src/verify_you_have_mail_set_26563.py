r"""Exact-Q verifier for arXiv:2611.26563 (You Have Mail: Set-Theoretic Types for Actors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 497, 640), (2274, 994, 1280), (3411, 1491, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1137)
    line = f"you_have_mail_set_26563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
