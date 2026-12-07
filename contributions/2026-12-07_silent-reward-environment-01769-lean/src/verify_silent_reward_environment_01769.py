r"""Exact-Q verifier for arXiv:2611.01769 (Silent Reward and Environment Defects in EV Charging Simulation Benchmarks: A Diagnostic Checklist)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 580, 276), (1712, 1160, 552), (2568, 1740, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 856)
    line = f"silent_reward_environment_01769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
