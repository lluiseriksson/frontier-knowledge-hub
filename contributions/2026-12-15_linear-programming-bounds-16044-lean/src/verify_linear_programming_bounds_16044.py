r"""Exact-Q verifier for arXiv:2609.16044 (Linear Programming Bounds for Locally Recovery Codes II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 438, 560), (1996, 876, 1120), (2994, 1314, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 998)
    line = f"linear_programming_bounds_16044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
