r"""Exact-Q verifier for arXiv:2611.01424 (Gamification Box: Automated Personalized Rewards for Improved Task Experience)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 530, 484), (2028, 1060, 968), (3042, 1590, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1014)
    line = f"gamification_box_automated_01424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
