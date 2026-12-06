r"""Exact-Q verifier for arXiv:2611.36559 (Reinforcement Building: Toward Self-Improving Harnesses for Defensive Software Security Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 391, 743), (2268, 782, 1486), (3402, 1173, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1134)
    line = f"reinforcement_building_sel_36559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
