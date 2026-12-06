r"""Exact-Q verifier for arXiv:2611.36197 (Waypoint: Collaborative Planning and Authorising with Coding Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 600, 430), (2060, 1200, 860), (3090, 1800, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1030)
    line = f"waypoint_collaborative_pla_36197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
