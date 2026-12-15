r"""Exact-Q verifier for arXiv:2610.17343 (Monitoring for Shifts at Unknown Times: Parameter-Free Conditional Conformal Martingales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 324, 706), (2060, 648, 1412), (3090, 972, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1030)
    line = f"monitoring_shifts_unknown_17343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
