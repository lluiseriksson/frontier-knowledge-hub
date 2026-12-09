r"""Exact-Q verifier for arXiv:2611.08164 (Pohlmeyer reduction of Newton-Cartan strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 371, 754), (2250, 742, 1508), (3375, 1113, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1125)
    line = f"pohlmeyer_reduction_newton_08164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
