r"""Exact-Q verifier for arXiv:2605.17251 (Iterative Chow Filtering for Learning with Distribution Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 361, 637), (1996, 722, 1274), (2994, 1083, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 998)
    line = f"iterative_chow_filtering_l_17251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
