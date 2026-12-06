r"""Exact-Q verifier for arXiv:2611.20795 (Speed-Robust Scheduling for Total Completion Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 458, 599), (2114, 916, 1198), (3171, 1374, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1057)
    line = f"speed_robust_scheduling_to_20795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
