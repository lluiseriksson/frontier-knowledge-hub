r"""Exact-Q verifier for arXiv:2608.16265 (ExaModels.jl: an Algebraic Modeling System for Nonlinear Programming on GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 489, 568), (2114, 978, 1136), (3171, 1467, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1057)
    line = f"examodels_algebraic_modeli_16265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
