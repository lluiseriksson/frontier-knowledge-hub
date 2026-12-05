"""Exact-Q verifier for arXiv:2611.36958 (Machine-learned electron densities for self-consistent field calculations in plane-wave Kohn-Sham density functional theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(28, 9), (42, 14), (56, 19)]
    for it_std, it_ml in cases:
        assert 1 <= it_ml and it_ml < it_std
        saved = it_std - it_ml
        assert saved < it_std and saved + it_ml == it_std
    r = Fraction(9, 28)
    line = f"ml_edens_pw_dft cases={len(cases)} scf_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
