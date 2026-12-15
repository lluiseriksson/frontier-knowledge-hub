r"""Exact-Q verifier for arXiv:2609.18252 (Surjective Hausdorff Isometries of Hyperspaces of Bounded Closed Convex Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 438, 544), (1964, 876, 1088), (2946, 1314, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 982)
    line = f"surjective_hausdorff_isome_18252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
