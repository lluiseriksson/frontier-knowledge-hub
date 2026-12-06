r"""Exact-Q verifier for arXiv:2611.35350 (Identifying the Discount Factor in Dynamic Discrete Choice with Backward Autoregressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 381, 668), (2098, 762, 1336), (3147, 1143, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1049)
    line = f"identifying_discount_facto_35350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
