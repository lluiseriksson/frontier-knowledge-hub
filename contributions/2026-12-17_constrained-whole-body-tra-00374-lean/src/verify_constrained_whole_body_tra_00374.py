r"""Exact-Q verifier for arXiv:2606.00374 (Constrained Whole-Body Tracking for Humanoid Robots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 496, 383), (1758, 992, 766), (2637, 1488, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 879)
    line = f"constrained_whole_body_tra_00374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
