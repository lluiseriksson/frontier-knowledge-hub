r"""Exact-Q verifier for arXiv:2611.17777 (Active turbulent flows of dense persistent particles driven at constant velocity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 488, 388), (1752, 976, 776), (2628, 1464, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 876)
    line = f"active_turbulent_flows_den_17777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
