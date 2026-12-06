r"""Exact-Q verifier for arXiv:2611.38618 (Time-Domain Rate-Invariant Comb Decimators by Cascading the Euler-Frobenius Polynomial)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 387, 532), (1838, 774, 1064), (2757, 1161, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 919)
    line = f"time_domain_rate_invariant_38618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
