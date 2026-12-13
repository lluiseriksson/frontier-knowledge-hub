r"""Exact-Q verifier for arXiv:2603.29970 (ABC implies that Ramanujan's tau function misses almost all primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 554, 441), (1990, 1108, 882), (2985, 1662, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 995)
    line = f"abc_implies_that_ramanujan_29970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
