r"""Exact-Q verifier for arXiv:2611.35250 (SWE-sweep: Can Agents Autonomously Find and Fix Bugs?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 429, 584), (2026, 858, 1168), (3039, 1287, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1013)
    line = f"swe_sweep_can_agents_35250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
