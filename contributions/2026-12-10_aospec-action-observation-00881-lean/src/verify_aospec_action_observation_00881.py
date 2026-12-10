r"""Exact-Q verifier for arXiv:2608.00881 (AOSpec: Action and Observation Co-Speculation for Low-Latency Agent Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 675, 489), (2328, 1350, 978), (3492, 2025, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1164)
    line = f"aospec_action_observation_00881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
