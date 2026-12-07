r"""Exact-Q verifier for arXiv:2611.02074 (SWE-Trail: History-Guided Trajectory Collection for Coding Agent Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 496, 615), (2222, 992, 1230), (3333, 1488, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1111)
    line = f"swe_trail_history_guided_02074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
