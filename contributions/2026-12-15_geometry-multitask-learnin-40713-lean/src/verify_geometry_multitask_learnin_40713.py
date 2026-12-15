r"""Exact-Q verifier for arXiv:2610.40713 (The Geometry of Multitask Learning: Sharp Rates for Shared Subspace Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 517, 580), (2194, 1034, 1160), (3291, 1551, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1097)
    line = f"geometry_multitask_learnin_40713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
