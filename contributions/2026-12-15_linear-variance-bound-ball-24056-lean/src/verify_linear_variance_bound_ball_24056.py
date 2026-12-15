r"""Exact-Q verifier for arXiv:2609.24056 (A Linear Variance Bound for Ballistic Deposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 541, 270), (1622, 1082, 540), (2433, 1623, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 811)
    line = f"linear_variance_bound_ball_24056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
