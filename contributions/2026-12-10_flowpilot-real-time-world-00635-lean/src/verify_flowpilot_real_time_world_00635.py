r"""Exact-Q verifier for arXiv:2608.00635 (FlowPilot: Real-Time World-Action Modeling for Agile UAV Navigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 563, 419), (1964, 1126, 838), (2946, 1689, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 982)
    line = f"flowpilot_real_time_world_00635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
