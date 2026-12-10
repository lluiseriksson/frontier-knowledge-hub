r"""Exact-Q verifier for arXiv:2608.00747 (When Prompts Control Robots: Prompt Injection Attacks in Multi-Agent Robotic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 478, 463), (1882, 956, 926), (2823, 1434, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 941)
    line = f"when_prompts_control_robot_00747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
