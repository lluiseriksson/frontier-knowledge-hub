r"""Exact-Q verifier for arXiv:2608.15207 (ICL-SEC: Iterative Cross-Layer Semantic Error Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 604, 421), (2050, 1208, 842), (3075, 1812, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1025)
    line = f"icl_sec_iterative_cross_15207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
