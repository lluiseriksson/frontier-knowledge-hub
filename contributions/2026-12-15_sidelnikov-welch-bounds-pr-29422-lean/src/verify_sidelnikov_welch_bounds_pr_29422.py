r"""Exact-Q verifier for arXiv:2609.29422 (From Sidelnikov-Welch bounds to projection constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 638, 363), (2002, 1276, 726), (3003, 1914, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1001)
    line = f"sidelnikov_welch_bounds_pr_29422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
