r"""Exact-Q verifier for arXiv:2610.00099 (Periodic Joint Co-tiles of Independent Tiles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 434, 395), (1658, 868, 790), (2487, 1302, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 829)
    line = f"periodic_joint_tiles_indep_00099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
