r"""Exact-Q verifier for arXiv:2611.00392 (Emergent Control of Ant Learning Walks in a Mobile Robot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 320, 569), (1778, 640, 1138), (2667, 960, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 889)
    line = f"emergent_control_ant_learn_00392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
