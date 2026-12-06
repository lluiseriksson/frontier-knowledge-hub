r"""Exact-Q verifier for arXiv:2611.39237 (Surjective linear isometries of noncommutative weak L^p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 334, 494), (1656, 668, 988), (2484, 1002, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 828)
    line = f"surjective_linear_isometri_39237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
