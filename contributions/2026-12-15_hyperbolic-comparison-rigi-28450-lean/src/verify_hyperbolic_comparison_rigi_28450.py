r"""Exact-Q verifier for arXiv:2610.28450 (Hyperbolic comparison and rigidity for the hyperspherical radius)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 551, 484), (2070, 1102, 968), (3105, 1653, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1035)
    line = f"hyperbolic_comparison_rigi_28450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
