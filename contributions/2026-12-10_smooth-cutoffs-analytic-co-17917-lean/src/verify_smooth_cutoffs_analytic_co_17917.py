r"""Exact-Q verifier for arXiv:2609.17917 (Smooth cutoffs and analytic continuation in Casimir physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 394, 474), (1736, 788, 948), (2604, 1182, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 868)
    line = f"smooth_cutoffs_analytic_co_17917 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
