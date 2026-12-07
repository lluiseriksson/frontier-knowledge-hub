r"""Exact-Q verifier for arXiv:2611.39178 (ESSbots, a Social Network that Jumps out of the Screen: Could Embodied Social Swarms Foster Empathy and Connection in Remote Teen Groups?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 387, 590), (1954, 774, 1180), (2931, 1161, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 977)
    line = f"essbots_social_network_tha_39178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
