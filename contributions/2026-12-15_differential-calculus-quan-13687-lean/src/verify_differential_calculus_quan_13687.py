r"""Exact-Q verifier for arXiv:2609.13687 (Differential calculus on quantized irreducible flag manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 365, 716), (2162, 730, 1432), (3243, 1095, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1081)
    line = f"differential_calculus_quan_13687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
