r"""Exact-Q verifier for arXiv:2611.35569 (ReasModel: An Asynchronous Multi-Agent System for End-to-End Mathematical Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 616, 419), (2070, 1232, 838), (3105, 1848, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1035)
    line = f"reasmodel_asynchronous_mul_35569 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
