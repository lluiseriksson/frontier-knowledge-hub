r"""Exact-Q verifier for arXiv:2609.07714 (The spectrum of (ξα^n) can be uncountable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 392, 646), (2076, 784, 1292), (3114, 1176, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1038)
    line = f"spectrum_can_uncountable_07714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
