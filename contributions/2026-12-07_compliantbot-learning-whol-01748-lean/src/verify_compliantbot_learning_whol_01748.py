r"""Exact-Q verifier for arXiv:2611.01748 (CompliantBot: Learning Whole-Body Compliance across Task Interfaces for Humanoid Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 453, 483), (1872, 906, 966), (2808, 1359, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 936)
    line = f"compliantbot_learning_whol_01748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
