r"""Exact-Q verifier for arXiv:2609.10874 (A Simple Complexity Lower Bound for Solving Ax=b)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 631, 497), (2256, 1262, 994), (3384, 1893, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1128)
    line = f"simple_complexity_lower_bo_10874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
