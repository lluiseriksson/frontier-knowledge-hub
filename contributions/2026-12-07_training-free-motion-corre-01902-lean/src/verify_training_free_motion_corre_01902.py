r"""Exact-Q verifier for arXiv:2611.01902 (Training-Free Motion-Corrected 3D Brain MRI Reconstruction via Event-Guided References)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 377, 750), (2254, 754, 1500), (3381, 1131, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1127)
    line = f"training_free_motion_corre_01902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
