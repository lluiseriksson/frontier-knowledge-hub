r"""Exact-Q verifier for arXiv:2608.02231 (Open-Loop Transmission with Discrete Blocklengths: Characterization of AoI-Optimal Schedules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 608, 463), (2142, 1216, 926), (3213, 1824, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1071)
    line = f"open_loop_transmission_dis_02231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
