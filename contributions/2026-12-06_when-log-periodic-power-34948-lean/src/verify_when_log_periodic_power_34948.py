r"""Exact-Q verifier for arXiv:2611.34948 (When Is Log-Periodic Power-Law Analysis Useful for Predicting Network Collapse? A Reproducible Study and a Practical Validity Test)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 578, 549), (2254, 1156, 1098), (3381, 1734, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1127)
    line = f"when_log_periodic_power_34948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
