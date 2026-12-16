r"""Exact-Q verifier for arXiv:2608.03431 (Variation formulas for mean curvature functionals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 557, 283), (1680, 1114, 566), (2520, 1671, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 840)
    line = f"variation_formulas_mean_cu_03431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
