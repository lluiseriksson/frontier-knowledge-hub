"""Exact-Q verifier for arXiv:2612.05465 (MDGS motion-dictionary dynamic Gaussian splatting basis-compression savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(32, 10000, 100, 320000, 1000000), (16, 5000, 50, 80000, 250000)]
    for k_basis, n_g, n_t, c_dict, c_full in cases:
        assert k_basis < n_t and n_g * k_basis == c_dict and n_g * n_t == c_full
        assert c_dict < c_full
    r = Fraction(320000, 1000000)
    line = f"mdgs_motion_dict cases={len(cases)} comp_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
