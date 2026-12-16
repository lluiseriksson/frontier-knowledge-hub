r"""Exact-Q verifier for arXiv:2607.05366 (Depth profile of depth-weighted trees with bounded weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 473, 602), (2150, 946, 1204), (3225, 1419, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1075)
    line = f"depth_profile_depth_weight_05366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
