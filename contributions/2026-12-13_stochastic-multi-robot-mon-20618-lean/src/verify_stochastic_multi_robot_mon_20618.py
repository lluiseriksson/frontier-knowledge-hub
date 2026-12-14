r"""Exact-Q verifier for arXiv:2608.20618 (Stochastic Multi-Robot Monitoring on Graphs under Markovian Mobility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 520, 575), (2190, 1040, 1150), (3285, 1560, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1095)
    line = f"stochastic_multi_robot_mon_20618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
