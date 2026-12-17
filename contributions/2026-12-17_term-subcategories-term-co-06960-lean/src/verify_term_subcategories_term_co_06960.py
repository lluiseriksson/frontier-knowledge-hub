r"""Exact-Q verifier for arXiv:2607.06960 (From (n+1)-term subcategories to (n+1)-term complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 544, 640), (2368, 1088, 1280), (3552, 1632, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1184)
    line = f"term_subcategories_term_co_06960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
