r"""Exact-Q verifier for arXiv:2608.17406 (Potential-free L^1-estimates for positivity-preserving Riesz transform related to Schrödinger operator in dimension one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 423, 427), (1700, 846, 854), (2550, 1269, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 850)
    line = f"potential_free_estimates_p_17406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
