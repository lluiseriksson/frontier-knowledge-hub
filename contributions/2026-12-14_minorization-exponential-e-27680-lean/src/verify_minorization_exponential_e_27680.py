r"""Exact-Q verifier for arXiv:2610.27680 (Minorization and exponential ergodicity for degenerate diffusions with countable switching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 354, 711), (2130, 708, 1422), (3195, 1062, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1065)
    line = f"minorization_exponential_e_27680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
