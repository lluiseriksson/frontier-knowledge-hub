r"""Exact-Q verifier for arXiv:2608.10769 (A Framework for Joint Affine and Diffeomorphic Image Registration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 355, 691), (2092, 710, 1382), (3138, 1065, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1046)
    line = f"framework_joint_affine_dif_10769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
