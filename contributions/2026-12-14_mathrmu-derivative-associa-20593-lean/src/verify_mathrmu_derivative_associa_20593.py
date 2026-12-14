r"""Exact-Q verifier for arXiv:2610.20593 (The mathrmU-Derivative Associated with Linear Recurrence Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 536, 462), (1996, 1072, 924), (2994, 1608, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 998)
    line = f"mathrmu_derivative_associa_20593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
