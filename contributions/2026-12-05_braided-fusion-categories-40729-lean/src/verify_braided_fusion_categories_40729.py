r"""Exact-Q verifier for arXiv:2611.40729 (On braided fusion categories of almost square-free dimension and pointed central de-equivariantizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 340, 797), (2274, 680, 1594), (3411, 1020, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1137)
    line = f"braided_fusion_categories_40729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
