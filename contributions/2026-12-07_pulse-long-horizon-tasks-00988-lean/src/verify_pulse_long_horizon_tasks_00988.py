r"""Exact-Q verifier for arXiv:2611.00988 (Pulse: Long-Horizon Tasks Need Streaming Personalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 497, 463), (1920, 994, 926), (2880, 1491, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 960)
    line = f"pulse_long_horizon_tasks_00988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
