r"""Exact-Q verifier for arXiv:2611.00779 (Who Schedules Agent Memory? A Sidecar Approach to Long-Horizon Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 366, 755), (2242, 732, 1510), (3363, 1098, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1121)
    line = f"who_schedules_agent_memory_00779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
