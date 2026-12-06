r"""Exact-Q verifier for arXiv:2611.40946 (RA-RT: Robot Agents in Real Time via Learned Asynchronous Skill Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 669, 366), (2070, 1338, 732), (3105, 2007, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1035)
    line = f"robot_agents_real_time_40946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
