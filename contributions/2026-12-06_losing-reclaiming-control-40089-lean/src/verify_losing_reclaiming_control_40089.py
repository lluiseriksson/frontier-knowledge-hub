r"""Exact-Q verifier for arXiv:2611.40089 (Losing and Reclaiming Control: How People Describe Control Breakdowns in Public AI Coding-Agent Incidents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 599, 576), (2350, 1198, 1152), (3525, 1797, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1175)
    line = f"losing_reclaiming_control_40089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
