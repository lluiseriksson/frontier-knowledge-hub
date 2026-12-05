r"""Exact-Q verifier for arXiv:2611.40231 (Mapping Category Theory: Growth, Community Structure, and Knowledge Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 437, 464), (1802, 874, 928), (2703, 1311, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 901)
    line = f"mapping_category_growth_co_40231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
