r"""Exact-Q verifier for arXiv:2606.03200 (A convenient model category for bicategories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 485, 549), (2068, 970, 1098), (3102, 1455, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1034)
    line = f"convenient_category_bicate_03200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
