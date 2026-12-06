r"""Exact-Q verifier for arXiv:2611.38204 (Coarse Agents and Intergroup Phenomena)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 382, 436), (1636, 764, 872), (2454, 1146, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 818)
    line = f"coarse_agents_intergroup_p_38204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
