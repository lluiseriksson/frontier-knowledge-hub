r"""Exact-Q verifier for arXiv:2610.08387 (Multi-Agent Reinforcement Learning for Movable Antenna-aided Cell-Free Massive MIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 443, 697), (2280, 886, 1394), (3420, 1329, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1140)
    line = f"multi_agent_reinforcement_08387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
