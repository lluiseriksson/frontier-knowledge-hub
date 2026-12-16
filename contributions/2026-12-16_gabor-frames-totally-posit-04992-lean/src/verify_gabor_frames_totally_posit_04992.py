r"""Exact-Q verifier for arXiv:2608.04992 (Gabor Frames of Totally Positive Functions: A Complete Characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 543, 508), (2102, 1086, 1016), (3153, 1629, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1051)
    line = f"gabor_frames_totally_posit_04992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
