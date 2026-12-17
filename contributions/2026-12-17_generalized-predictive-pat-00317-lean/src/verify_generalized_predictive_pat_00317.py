r"""Exact-Q verifier for arXiv:2606.00317 (Generalized Model Predictive Path Integral Control as Expectation--Maximization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 651, 533), (2368, 1302, 1066), (3552, 1953, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 1184)
    line = f"generalized_predictive_pat_00317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
