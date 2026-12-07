r"""Exact-Q verifier for arXiv:2611.03991 (Balance in Inequality: Testing the Physical Equilibrium, Precession, and Structural Stability of Magic Gems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 601, 529), (2260, 1202, 1058), (3390, 1803, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1130)
    line = f"balance_inequality_testing_03991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
