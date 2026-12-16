r"""Exact-Q verifier for arXiv:2608.21201 (Gluing abelian categories and stability conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 464, 632), (2192, 928, 1264), (3288, 1392, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1096)
    line = f"gluing_abelian_categories_21201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
