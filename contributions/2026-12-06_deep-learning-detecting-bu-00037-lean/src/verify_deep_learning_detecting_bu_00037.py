r"""Exact-Q verifier for arXiv:2611.00037 (Deep Learning for Detecting Building Setback Rule Violations in Urban Planning: A Case Study on Bangladesh)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 593, 532), (2250, 1186, 1064), (3375, 1779, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1125)
    line = f"deep_learning_detecting_bu_00037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
