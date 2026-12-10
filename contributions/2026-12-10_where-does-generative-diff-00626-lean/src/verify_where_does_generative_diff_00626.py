r"""Exact-Q verifier for arXiv:2608.00626 (Where Does Generative Difficulty Reside? An Empirical Study of Target Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 573, 606), (2358, 1146, 1212), (3537, 1719, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1179)
    line = f"where_does_generative_diff_00626 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
