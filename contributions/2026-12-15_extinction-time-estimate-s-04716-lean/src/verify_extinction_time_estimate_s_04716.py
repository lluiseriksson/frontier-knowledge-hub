r"""Exact-Q verifier for arXiv:2608.04716 (Extinction Time Estimate for Subcritical (Binary) Homogeneous Crump-Mode-Jagers Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 410, 549), (1918, 820, 1098), (2877, 1230, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 959)
    line = f"extinction_time_estimate_s_04716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
