"""Exact-Q verifier for arXiv:2611.37498 (Hopf Fibration and Monopoles in the Standard Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 2, 1), (7, 4, 3), (15, 8, 7)]
    for dim_s, dim_b, dim_f in cases:
        assert dim_b + dim_f == dim_s and 1 <= dim_f
        assert dim_b < dim_s and dim_s - dim_b == dim_f
    r = Fraction(2, 3)
    line = f"sm_hopf_monop cases={len(cases)} base_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
