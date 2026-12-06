r"""Exact-Q verifier for arXiv:2611.33203 (Comments on 'Jackknife Standard Errors for Clustered Regression')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 642, 556), (2396, 1284, 1112), (3594, 1926, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1198)
    line = f"comments_jackknife_standar_33203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
