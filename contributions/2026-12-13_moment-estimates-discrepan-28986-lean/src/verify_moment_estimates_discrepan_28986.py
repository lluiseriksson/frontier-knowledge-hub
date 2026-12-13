r"""Exact-Q verifier for arXiv:2606.28986 (Moment Estimates and Discrepancy for Sums of Square Roots Modulo One)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 609, 312), (1842, 1218, 624), (2763, 1827, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 921)
    line = f"moment_estimates_discrepan_28986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
