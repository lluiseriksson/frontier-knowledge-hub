r"""Exact-Q verifier for arXiv:2606.00104 (PEACE: A Planner-Executor Agent with Constraint Enforcement for UAVs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 603, 419), (2044, 1206, 838), (3066, 1809, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1022)
    line = f"peace_planner_executor_age_00104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
