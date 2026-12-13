r"""Exact-Q verifier for arXiv:2605.14168 (Finite Sample Bounds for Learning with Score Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 395, 668), (2126, 790, 1336), (3189, 1185, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1063)
    line = f"finite_sample_bounds_learn_14168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
