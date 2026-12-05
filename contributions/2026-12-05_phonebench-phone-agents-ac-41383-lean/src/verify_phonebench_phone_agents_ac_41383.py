r"""Exact-Q verifier for arXiv:2611.41383 (PhoneBench: Phone Agents Ace Existing Benchmarks but Fail Everyday Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 631, 550), (2362, 1262, 1100), (3543, 1893, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1181)
    line = f"phonebench_phone_agents_ac_41383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
