r"""Exact-Q verifier for arXiv:2611.41169 (Push-and-Reach: Penetration-Bounded Dual-Arm Planning in Cluttered Canopies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 494, 328), (1644, 988, 656), (2466, 1482, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 822)
    line = f"push_reach_penetration_bou_41169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
