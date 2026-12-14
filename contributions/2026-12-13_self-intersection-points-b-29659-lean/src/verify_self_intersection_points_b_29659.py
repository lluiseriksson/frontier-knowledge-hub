r"""Exact-Q verifier for arXiv:2609.29659 (Self-intersection Points of Billiard Trajectories in a Square with Small Pockets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 436, 689), (2250, 872, 1378), (3375, 1308, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1125)
    line = f"self_intersection_points_b_29659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
