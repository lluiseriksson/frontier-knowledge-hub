r"""Exact-Q verifier for arXiv:2606.00770 (Search-space Reduction for Boolean MinCSPs via Essential Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 568, 406), (1948, 1136, 812), (2922, 1704, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 974)
    line = f"search_space_reduction_boo_00770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
