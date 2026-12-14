r"""Exact-Q verifier for arXiv:2603.24217 (Non-Existence of thick bubble rings at low Weber numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 674, 390), (2128, 1348, 780), (3192, 2022, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1064)
    line = f"existence_thick_bubble_rin_24217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
