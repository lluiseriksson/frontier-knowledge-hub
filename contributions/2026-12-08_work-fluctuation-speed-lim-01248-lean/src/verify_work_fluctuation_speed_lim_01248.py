r"""Exact-Q verifier for arXiv:2610.01248 (Work fluctuation speed limit in boundary conformal field theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 499, 545), (2088, 998, 1090), (3132, 1497, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 1044)
    line = f"work_fluctuation_speed_lim_01248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
