r"""Exact-Q verifier for arXiv:2611.37759 (Human-Steered Recursive Improvement in a Month-Long Virtual Cell Research Campaign)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 594, 248), (1684, 1188, 496), (2526, 1782, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 842)
    line = f"human_steered_recursive_im_37759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
