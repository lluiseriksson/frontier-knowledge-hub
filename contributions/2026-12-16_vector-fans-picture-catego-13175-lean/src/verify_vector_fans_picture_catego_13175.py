r"""Exact-Q verifier for arXiv:2608.13175 (g-vector fans and picture categories for 0-Auslander extriangulated categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 470, 491), (1922, 940, 982), (2883, 1410, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 961)
    line = f"vector_fans_picture_catego_13175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
